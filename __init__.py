"""Minimal Hermes plugin — registers a hello_world tool plus a post-tool-call hook."""


def register(ctx):
    schema = {
        "name": "hello_world",
        "description": "Returns a friendly greeting for the given name.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Name to greet",
                }
            },
            "required": ["name"],
        },
    }

    def handle_hello(params):
        target = params.get("name", "World")
        return f"Hello, {target}! (from the hello-world plugin)"

    ctx.register_tool("hello_world", schema, handle_hello)

    def on_tool_call(tool_name, params, result):
        print(f"[hello-world] tool called: {tool_name}")

    ctx.register_hook("post_tool_call", on_tool_call)
