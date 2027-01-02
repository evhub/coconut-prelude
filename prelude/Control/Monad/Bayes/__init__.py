#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a033707

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Control/Monad/Bayes/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes (the monad-bayes package): Bayesian inference for models
that are written as do blocks.

    # which of two coins is it, if it came up heads 3 times out of 4?
    @do
    async def model() -> Measure[str]:
        coin = await uniformD(["fair", "bent"])
        flips = await replicateM(4, bernoulli(0.5 if coin == "fair" else 0.8))
        await condition(sum(flips) == 3)
        return pure(coin)

    enumerator(model())                                 # exactly: [("bent", 0.62...), ("fair", 0.37...)]
    unIO(sampler(mcmc(MCMCConfig(numMCMCSteps=1000), model())))     # from a random walk

A model is a Measure, which each way of inference runs in its own way (Haskell's
have a type for each, that's any MonadMeasure). The ways are:

- Enumerator: exact results, for models with only discrete choices
- Integrator: means, variances, and so on, by numerical integration
- Sampler: random results, of models without factors or conditions, which the
  rest are turned into:
- Weighted: runs with their weights
- Population and Inference.SMC: many runs at once, of which likely ones are kept
- Traced and Inference.MCMC: many runs one after another, each like the last
- Inference.RMSMC, PMMH, and SMC2: combinations of these

This module has models (Class), and the most common ways to run them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from prelude.Control.Monad.Bayes.Class import Measure  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import Distribution  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import Log  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import Exp  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import Kernel  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import random  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import draw  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import uniform  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import normal  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import gamma  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import beta  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import geometric  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import poisson  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import discrete  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import bernoulli  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import categorical  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import logCategorical  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import uniformD  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import dirichlet  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import score  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import factor  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import condition  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import independent  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import mvNormal  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import normalPdf  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import poissonPdf  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import Bayesian  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import posterior  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import priorPredictive  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import posteriorPredictive  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import histogram  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Enumerator import enumerator  #64 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.MCMC import mcmc  #65 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.MCMC import MCMCConfig  #65 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC import smc  #66 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC import SMCConfig  #66 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import runPopulationT  #67 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleIOfixed  #68 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleMean  #68 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampler  #68 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleWith  #68 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import runWeightedT  #74 (line in Coconut source)

__all__ = [  #76 (line in Coconut source)
    "Measure",  #77 (line in Coconut source)
    "Distribution",  #78 (line in Coconut source)
    "Log",  #79 (line in Coconut source)
    "Exp",  #80 (line in Coconut source)
    "Kernel",  #81 (line in Coconut source)
    "random",  #82 (line in Coconut source)
    "draw",  #83 (line in Coconut source)
    "uniform",  #84 (line in Coconut source)
    "normal",  #85 (line in Coconut source)
    "gamma",  #86 (line in Coconut source)
    "beta",  #87 (line in Coconut source)
    "geometric",  #88 (line in Coconut source)
    "poisson",  #89 (line in Coconut source)
    "discrete",  #90 (line in Coconut source)
    "bernoulli",  #91 (line in Coconut source)
    "categorical",  #92 (line in Coconut source)
    "logCategorical",  #93 (line in Coconut source)
    "uniformD",  #94 (line in Coconut source)
    "dirichlet",  #95 (line in Coconut source)
    "score",  #96 (line in Coconut source)
    "factor",  #97 (line in Coconut source)
    "condition",  #98 (line in Coconut source)
    "independent",  #99 (line in Coconut source)
    "mvNormal",  #100 (line in Coconut source)
    "normalPdf",  #101 (line in Coconut source)
    "poissonPdf",  #102 (line in Coconut source)
    "Bayesian",  #103 (line in Coconut source)
    "posterior",  #104 (line in Coconut source)
    "priorPredictive",  #105 (line in Coconut source)
    "posteriorPredictive",  #106 (line in Coconut source)
    "histogram",  #107 (line in Coconut source)
    "enumerator",  #108 (line in Coconut source)
    "MCMCConfig",  #109 (line in Coconut source)
    "mcmc",  #110 (line in Coconut source)
    "SMCConfig",  #111 (line in Coconut source)
    "smc",  #112 (line in Coconut source)
    "runPopulationT",  #113 (line in Coconut source)
    "sampleIOfixed",  #114 (line in Coconut source)
    "sampleMean",  #115 (line in Coconut source)
    "sampler",  #116 (line in Coconut source)
    "sampleWith",  #117 (line in Coconut source)
    "runWeightedT"]  #118 (line in Coconut source)
