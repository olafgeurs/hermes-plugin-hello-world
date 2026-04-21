# hermes-plugin-hello-world

Minimal [Hermes](https://github.com/NousResearch/hermes-agent) plugin used to
smoke-test the plugin-install flow on privateassistant.ai. Registers a
`hello_world` tool plus a `post_tool_call` hook that prints a debug line.

## Install

Via the account portal (`/account` → Plugins → Install from git URL):

- **Name**: `hello-world`
- **Git URL**: `https://github.com/olafgeurs/hermes-plugin-hello-world`

Manually inside an agent container:

```sh
git clone https://github.com/olafgeurs/hermes-plugin-hello-world \
  /opt/data/plugins/hello-world
```

Restart the agent so `discover_plugins()` picks it up.
