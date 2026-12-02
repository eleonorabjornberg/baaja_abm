create table baaja_story.guest_rate_limits (
  day_utc date not null,
  scope text not null check (scope in ('browser','network')),
  subject text not null check (length(subject) between 36 and 64),
  used integer not null default 0 check (used between 0 and 30),
  primary key (day_utc, scope, subject)
);
alter table baaja_story.guest_rate_limits enable row level security;
revoke all on baaja_story.guest_rate_limits from public, anon, authenticated;
grant usage on schema baaja_story to service_role;
grant select, insert, update, delete on baaja_story.guest_rate_limits to service_role;
grant insert on baaja_story.approved_comparisons to service_role;

create or replace function public.baaja_guest_consume(p_browser uuid, p_network text)
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare
  today date := (now() at time zone 'UTC')::date;
  browser_count integer;
  network_count integer;
begin
  if p_browser is null or p_network is null or p_network !~ '^[0-9a-f]{64}$' then
    raise invalid_parameter_value;
  end if;

  delete from baaja_story.guest_rate_limits where day_utc < today - 2;
  insert into baaja_story.guest_rate_limits(day_utc, scope, subject)
    values (today, 'network', p_network) on conflict do nothing;
  select used into network_count from baaja_story.guest_rate_limits
    where day_utc = today and scope = 'network' and subject = p_network for update;
  if network_count >= 30 then
    select used into browser_count from baaja_story.guest_rate_limits
      where day_utc = today and scope = 'browser' and subject = p_browser::text;
    return jsonb_build_object('remaining',5 - coalesce(browser_count,0),'limited','network');
  end if;

  insert into baaja_story.guest_rate_limits(day_utc, scope, subject)
    values (today, 'browser', p_browser::text) on conflict do nothing;
  select used into browser_count from baaja_story.guest_rate_limits
    where day_utc = today and scope = 'browser' and subject = p_browser::text for update;
  if browser_count >= 5 then
    return jsonb_build_object('remaining',0,'limited','browser');
  end if;

  update baaja_story.guest_rate_limits set used = used + 1
    where day_utc = today and ((scope = 'browser' and subject = p_browser::text)
                           or (scope = 'network' and subject = p_network));
  return jsonb_build_object('remaining',4 - browser_count);
end;
$$;

create function public.baaja_guest_approve(
  p_browser uuid, proposal uuid, story_id text, from_case text, to_case text
) returns boolean language sql security invoker set search_path = '' as $$
  insert into baaja_story.approved_comparisons(operator_id,proposal_id,story,reference_case,comparison_case)
    values (p_browser,proposal,story_id,from_case,to_case) on conflict do nothing;
  select true;
$$;

revoke all on function public.baaja_guest_consume(uuid,text) from public, anon, authenticated;
revoke all on function public.baaja_guest_approve(uuid,uuid,text,text,text) from public, anon, authenticated;
grant execute on function public.baaja_guest_consume(uuid,text) to service_role;
grant execute on function public.baaja_guest_approve(uuid,uuid,text,text,text) to service_role;
