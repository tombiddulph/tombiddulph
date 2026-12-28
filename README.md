[![Tom Biddulph, .NET engineer in Leeds, UK. Open my interactive terminal portfolio.](terminal.svg?v=2)](https://terminal.tommyb.dev)

I build distributed systems in .NET. I like being able to reproduce a messaging bug on my laptop and follow a request across queues and workers in production.

That first problem led me to write an Azure Service Bus emulator. Then I wrote a second one in [Blood](https://blood-lang.org/) to see how small I could make it.

[**Open my terminal portfolio ↗**](https://terminal.tommyb.dev) and try `projects` or `help`.

## Selected projects

| Project | What you can do with it |
| --- | --- |
| **[Service Bus Lite](https://github.com/tombiddulph/servicebus-lite)** | Test with the official Azure Service Bus SDKs locally, inspect dead letters in Blazor and persist messages in SQLite. No Azure subscription or SQL Server required. |
| **[ServiceBlood](https://github.com/tombiddulph/serviceblood)** | Run a second implementation of the broker in a 1.28 MB native binary. |
| **[Linked Traces for Grafana](https://github.com/tombiddulph/grafana-linked-traces)** | See where time goes between asynchronous workers on one timeline. This prototype uses existing OpenTelemetry span links. |
| **[BlazorTerm](https://github.com/tombiddulph/BlazorTerm)** | Explore my portfolio through a shell, pipe commands together and inspect the traces they generate. |
| **[Reference Switcher](https://github.com/tombiddulph/ReferenceSwitcher)** | Swap a NuGet package for a local project in Rider, debug it and restore the original reference. |
| **[Azure Functions Test Host](https://github.com/tombiddulph/azure-functions-dotnet-worker-test-host)** | Run integration tests against isolated .NET Functions without deploying to Azure. |

## Upstream work

- [OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/49399) — Added configuration for how the Azure Monitor exporter maps HTTP responses to success or failure.
- [Pulumi Azure Native](https://github.com/pulumi/pulumi-azure-native/issues/4801) — Requested a Service Bus API update to expose queue `userMetadata`.
- [Grafana](https://github.com/grafana/grafana/issues/138845) — Proposed a shared waterfall for linked traces in Explore.

## After hours

I'm experimenting with Native AOT and running a radio station on my Kubernetes homelab. Away from the keyboard, you'll usually find me cycling around Yorkshire, running or lifting weights.
