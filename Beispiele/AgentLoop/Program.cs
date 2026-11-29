var runner = new AgentRunner(new FakeModel(), new StatusTool());
var result = await runner.RunAsync(3, CancellationToken.None);
Console.WriteLine(result);
if (result != "Completed") Environment.ExitCode = 1;

/// <summary>Eine Modellentscheidung; keine Autorisierung.</summary>
public sealed record Decision(string Action, string Argument);
/// <summary>Abstraktion für einen Modellanbieter.</summary>
public interface IModel
{
    /// <summary>Ermittelt die nächste Aktion anhand der bisherigen Ergebnisse.</summary>
    Task<Decision> NextAsync(IReadOnlyList<string> history, CancellationToken ct);
}
/// <summary>Deterministischer Fake für lokale Tests.</summary>
public sealed class FakeModel : IModel
{
    /// <inheritdoc />
    public Task<Decision> NextAsync(IReadOnlyList<string> history, CancellationToken ct)
        => Task.FromResult(history.Count == 0 ? new Decision("status", "T-001") : new Decision("finish", ""));
}
/// <summary>Eng begrenztes lesendes Werkzeug.</summary>
public sealed class StatusTool
{
    /// <summary>Liefert den Status einer bekannten Testaufgabe.</summary>
    public string Execute(string id) => id == "T-001" ? "Ready" : "Unknown";
}
/// <summary>Führt einen begrenzten, kontrollierten Agentenlauf aus.</summary>
public sealed class AgentRunner(IModel model, StatusTool tool)
{
    /// <summary>Stoppt bei Abschluss, Policy-Verletzung oder Schrittlimit.</summary>
    public async Task<string> RunAsync(int maxSteps, CancellationToken ct)
    {
        var history = new List<string>();
        for (var step = 0; step < maxSteps; step++)
        {
            ct.ThrowIfCancellationRequested();
            var decision = await model.NextAsync(history.AsReadOnly(), ct);
            if (decision.Action == "finish")
                return history.Contains("Ready") ? "Completed" : "Unverified";
            if (decision.Action != "status" || decision.Argument != "T-001")
                return "Denied";
            history.Add(tool.Execute(decision.Argument));
        }
        return "BudgetExceeded";
    }
}
