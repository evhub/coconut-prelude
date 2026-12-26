#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80c435c3

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Control/Monad/Bayes/Inference/MCMC.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes.Inference.MCMC: Markov chain Monte Carlo, whose results
are each made from the last by a small change.

    config = MCMCConfig(numMCMCSteps=5000, numBurnIn=1000)
    xs = unIO(sampler(mcmc(config, model)))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Control.Monad.Bayes.Internal import Measure  #11 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import MHResult  #12 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import TracedT  #12 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import Trace  #12 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import burnIn  #12 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import mh  #12 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import mhTransWithBool  #12 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import traced  #12 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import unweighted  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #22 (line in Coconut source)
from prelude.Pipes import Producer  #23 (line in Coconut source)
from prelude.Pipes import yield_  #23 (line in Coconut source)


class SingleSiteMH(_coconut.collections.namedtuple("SingleSiteMH", ())):  #26 (line in Coconut source)
    """
    data Proposal = SingleSiteMH
    -- each step draws one number again
    """  #30 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    Proposal = _coconut.TypeAliasType("Proposal", 'SingleSiteMH')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    Proposal = _coconut_type_alias('Proposal', 'SingleSiteMH', _coconut.globals())  #33 (line in Coconut source)



class MCMCConfig(_coconut.NamedTuple("MCMCConfig", [("proposal", 'Proposal'), ("numMCMCSteps", 'int'), ("numBurnIn", 'int')])):  #36 (line in Coconut source)
    """
    data MCMCConfig = MCMCConfig { proposal :: Proposal, numMCMCSteps :: Int, numBurnIn :: Int }
    """  #43 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('proposal', 'numMCMCSteps', 'numBurnIn')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        proposal: Proposal  #36 (line in Coconut source)
        numMCMCSteps: int  #36 (line in Coconut source)
        numBurnIn: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (proposal, numMCMCSteps, numBurnIn,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    def __new__(cls,  #36 (line in Coconut source)
        proposal: Proposal=SingleSiteMH(),  #37 (line in Coconut source)
        numMCMCSteps: int=1,  #38 (line in Coconut source)
        numBurnIn: int=0):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (proposal, numMCMCSteps, numBurnIn))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #36 (line in Coconut source)
        _field_defaults = {"proposal": __new__.__defaults__[0], "numMCMCSteps": __new__.__defaults__[1], "numBurnIn": __new__.__defaults__[2]}  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('proposal', 'numMCMCSteps', 'numBurnIn'))  #36 (line in Coconut source)

defaultMCMCConfig = MCMCConfig()  #46 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def mcmc(config: MCMCConfig, m: _coconut.typing.Union[TracedT[_coconut_typevar_A_0], Measure[_coconut_typevar_A_0]]) -> Measure[T.List[_coconut_typevar_A_0]]:  #49 (line in Coconut source)
    """
    mcmc :: MonadDistribution m => MCMCConfig -> TracedT (WeightedT m) a -> m [a]
    -- the results of the steps after the first numBurnIn, last first
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(burnIn)(config.numBurnIn, unweighted(mh(config.numMCMCSteps, m)))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mcmc)  #49 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def mcmcP(config: MCMCConfig, m: Measure[_coconut_typevar_A_1]) -> Producer[MHResult[_coconut_typevar_A_1], T.Any]:  #57 (line in Coconut source)
    """
    mcmcP :: MonadDistribution m => MCMCConfig -> TracedT m a -> Producer (MHResult a) m ()
    -- the same as a pipe, which goes on for as long as it's asked to, and
    --  starts once a run is possible
    """  #62 (line in Coconut source)

    @_coconut_tco  #64 (line in Coconut source)
    def walk(t: Trace[_coconut_typevar_A_1], skipped: int) -> Producer[MHResult[_coconut_typevar_A_1], T.Any]:  #64 (line in Coconut source)
        return _coconut_tail_call_of(lift(mhTransWithBool(m, t)).__bind__)(lambda result: (  #65 (line in Coconut source)
            yield_(result).__bind__(lambda _: walk(result.trace, skipped))  #66 (line in Coconut source)
            if skipped >= config.numBurnIn  #67 (line in Coconut source)
            else walk(result.trace, skipped + 1)))  #68 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(walk, None, lambda: {"Trace": lambda: Trace, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "int": lambda: int, "Producer": lambda: Producer, "MHResult": lambda: MHResult, "T": lambda: T})  #64 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def begin(t: Trace[_coconut_typevar_A_1]) -> Producer[MHResult[_coconut_typevar_A_1], T.Any]:  #71 (line in Coconut source)
        if t.probDensity:  #72 (line in Coconut source)
            return _coconut_tail_call_of(walk)(t, 0)  #72 (line in Coconut source)
        return _coconut_tail_call_of(lift(first).__bind__)(begin)  #72 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(begin, None, lambda: {"Trace": lambda: Trace, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "Producer": lambda: Producer, "MHResult": lambda: MHResult, "T": lambda: T})  #71 (line in Coconut source)


    first = unweighted(traced(m).traceDist)  #74 (line in Coconut source)
    return _coconut_tail_call_of(lift(first).__bind__)(begin)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mcmcP)  #57 (line in Coconut source)


__all__ = [  #78 (line in Coconut source)
    "SingleSiteMH",  #79 (line in Coconut source)
    "Proposal",  #80 (line in Coconut source)
    "MCMCConfig",  #81 (line in Coconut source)
    "defaultMCMCConfig",  #82 (line in Coconut source)
    "mcmc",  #83 (line in Coconut source)
    "mcmcP"]  #84 (line in Coconut source)
