#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf185906f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Parallel/Strategies.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Parallel.Strategies (from the parallel package): deterministic
parallelism.

A Strategy here is a map-like function, (func, iterable) -> iterable,
that decides how to evaluate func over the iterable: rseq evaluates in
order (Coconut's map), rpar in a thread pool (Coconut's thread_map,
which runs CPU-bound code in parallel on free-threaded Python), and
rparProcesses in a process pool (Coconut's process_map, for CPU-bound
work; func and the items must be pickleable). Haskell's strategies
describe how to evaluate an already-built lazy structure, which has no
equivalent under strict evaluation, so these strategies instead say how
to map a function.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import rebuild  #18 (line in Coconut source)
from prelude.base.foldable import toList  #19 (line in Coconut source)
from prelude.Data.Traversable import mapAccumL  #20 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    Strategy = _coconut.TypeAliasType("Strategy", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Iterable[T.Any]], _coconut.typing.Iterable[T.Any]]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Strategy = _coconut_type_alias('Strategy', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Iterable[T.Any]], _coconut.typing.Iterable[T.Any]]', _coconut.globals())  #23 (line in Coconut source)



#: rseq :: Strategy a
#: -- evaluate sequentially
rseq: Strategy = map  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)

#: rpar :: Strategy a
#: -- evaluate in parallel, in threads
rpar: Strategy = thread_map  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)

#: rparProcesses :: Strategy a
#: -- evaluate in parallel, in processes
rparProcesses: Strategy = process_map  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

#: r0 :: Strategy a
#: -- (strict Python always evaluates, so this is rseq)
r0: Strategy = rseq  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
rdeepseq: Strategy = rseq  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


def parListChunk(n: int, strategy: Strategy) -> Strategy:  #44 (line in Coconut source)
    """
    parListChunk :: Int -> Strategy a -> Strategy [a]
    -- like strategy, but handing items to workers n at a time
    """  #48 (line in Coconut source)
    return (  #49 (line in Coconut source)
        _coconut_partial(T.cast(T.Any, strategy), chunksize=n)  #50 (line in Coconut source)
        if strategy in (rpar, rparProcesses)  #51 (line in Coconut source)
        else strategy)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parListChunk)  #44 (line in Coconut source)


def parList(strategy: Strategy) -> Strategy:  #56 (line in Coconut source)
    """
    parList :: Strategy a -> Strategy [a]
    """  #59 (line in Coconut source)
    return strategy  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parList)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def parListN(n: int, strategy: Strategy) -> Strategy:  #63 (line in Coconut source)
    """
    parListN :: Int -> Strategy a -> Strategy [a]
    -- the first n elements with strategy, and the rest with rseq
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(parListSplitAt)(n, strategy, rseq)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parListN)  #63 (line in Coconut source)


def parListSplitAt(n: int, first: Strategy, second: Strategy) -> Strategy:  #71 (line in Coconut source)
    """
    parListSplitAt :: Int -> Strategy [a] -> Strategy [a] -> Strategy [a]
    -- the first n elements with one strategy, and the rest with another
    """  #75 (line in Coconut source)
    return lambda func, xs: _at(n, func, list(xs), first, second)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parListSplitAt)  #71 (line in Coconut source)


def _at(  #79 (line in Coconut source)
    n: int,  #80 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #81 (line in Coconut source)
    xs: T.List[T.Any],  #82 (line in Coconut source)
    first: Strategy,  #83 (line in Coconut source)
    second: Strategy) -> _coconut.typing.Iterable[T.Any]:  #84 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: first(func, xs[:n]), lambda: second(func, xs[n:]))))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #79 (line in Coconut source)


def parBuffer(n: int, strategy: Strategy) -> Strategy:  #89 (line in Coconut source)
    """
    parBuffer :: Int -> Strategy a -> Strategy [a]
    -- lazily, n elements at a time, so that xs can be infinite:
    --  parBuffer(8, rpar)(fetch, count())$[:20]
    """  #94 (line in Coconut source)
    return lambda func, xs: (flatten)((map)(  #95 (line in Coconut source)
        lambda group: list(strategy(func, group)),  #96 (line in Coconut source)
        groupsof(n, xs)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parBuffer)  #89 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def parMap(strategy: Strategy, func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #100 (line in Coconut source)
    """
    parMap :: Strategy b -> (a -> b) -> [a] -> [b]
    -- e.g. parMap(rpar, expensive, xs); the result has the type of xs
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, strategy(func, xs))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMap)  #100 (line in Coconut source)


def parTraversable(strategy: Strategy) -> _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any]:  #108 (line in Coconut source)
    """
    parTraversable :: Traversable t => Strategy a -> Strategy (t a)
    -- applies func to every element of any Traversable, giving the same shape
    """  #112 (line in Coconut source)
    return _coconut_partial(parFmap, strategy)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parTraversable)  #108 (line in Coconut source)


def parFmap(strategy: Strategy, func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #116 (line in Coconut source)
    """
    parFmap :: Traversable t => Strategy b -> (a -> b) -> t a -> t b
    -- parMap, for any Traversable: parFmap(rpar, expensive, tree)
    """  #120 (line in Coconut source)
    _coconut_where_results_0 = list(strategy(func, toList(xs)))  #122 (line in Coconut source)


    return mapAccumL(lambda i, _: (i + 1, _coconut_where_results_0[i]), 0, xs)[1]  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parFmap)  #116 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def using(xs: _coconut.typing.Iterable[T.Any], strategy: Strategy) -> T.Any:  #125 (line in Coconut source)
    """
    using :: a -> Strategy a -> a
    -- evaluates (the items of) xs with strategy; e.g. using(map(f, xs), rpar)
    --  runs f over xs in parallel (Coconut's map objects remember their
    --  function and inputs, which is what using takes apart)
    """  #131 (line in Coconut source)
    if (isinstance)(xs, map):  # type: ignore  #132 (line in Coconut source)
        return _coconut_tail_call_of(rebuild)(xs, strategy(xs.func, *xs.iters))  # type: ignore  #132 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, strategy(ident, xs))  # type: ignore  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(using)  #125 (line in Coconut source)


withStrategy = lambda strategy, xs: using(xs, strategy)  #135 (line in Coconut source)


__all__ = [  #138 (line in Coconut source)
    "Strategy",  #139 (line in Coconut source)
    "rseq",  #140 (line in Coconut source)
    "rpar",  #141 (line in Coconut source)
    "rparProcesses",  #142 (line in Coconut source)
    "r0",  #143 (line in Coconut source)
    "rdeepseq",  #144 (line in Coconut source)
    "parListChunk",  #145 (line in Coconut source)
    "parList",  #146 (line in Coconut source)
    "parListN",  #147 (line in Coconut source)
    "parListSplitAt",  #148 (line in Coconut source)
    "parBuffer",  #149 (line in Coconut source)
    "parMap",  #150 (line in Coconut source)
    "parTraversable",  #151 (line in Coconut source)
    "parFmap",  #152 (line in Coconut source)
    "using",  #153 (line in Coconut source)
    "withStrategy"]  #154 (line in Coconut source)
