defmodule Coop.Accounting.PatronageEngine do
  @moduledoc """
  Calculates dynamic allocation vectors and Subchapter T dividend distributions.
  """

  @allocation_vector %{
    clinical_ops: 0.62,
    treasury_reserve: 0.14,
    health_corps: 0.12,
    indemnity_escrow: 0.08,
    excess_insurance: 0.04
  }

  @spec calculate_allocations(number()) :: map()
  def calculate_allocations(gross_revenue) do
    Enum.into(@allocation_vector, %{}, fn {key, percentage} ->
      {key, gross_revenue * percentage}
    end)
  end
end
