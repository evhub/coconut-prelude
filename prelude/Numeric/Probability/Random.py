#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe96857df

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Numeric/Probability/Random.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Probability.Random: picking values from distributions.

    import prelude.Numeric.Probability.Distribution as Dist
    import prelude.Numeric.Probability.Random as Rnd
    from prelude import replicateM
    from prelude.System.Random import mkStdGen

    die = Dist.uniform(range(1, 7))
    throws = replicateM(3, Rnd.pick(die))
    Rnd.run(throws)                 # an IO action
    Rnd.runSeed(mkStdGen(1), throws)

Haskell's T here is a Rand of Control.Monad.Random, so all of that module's functions work with these
too, and pick is an action of any monad with random numbers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

import prelude.Numeric.Probability.Distribution as _Dist  #20 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.foldable import sequenceA  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.io import print as _print  #23 (line in Coconut source)
from prelude.Control.Monad.Random import Rand  #24 (line in Coconut source)
from prelude.Control.Monad.Random import evalRand  #24 (line in Coconut source)
from prelude.Control.Monad.Random import evalRandIO  #24 (line in Coconut source)
from prelude.Control.Monad.Random import getRandomR  #24 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import Dist  #25 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import Select  #25 (line in Coconut source)
from prelude.System.Random import StdGen  #26 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    Rnd = _coconut.TypeAliasType("Rnd", 'Rand[StdGen, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Rnd = _coconut_type_alias('Rnd', 'Rand[StdGen, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #28 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def run(action: Rnd[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #31 (line in Coconut source)
    """
    run :: T a -> IO a
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(evalRandIO)(action)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #31 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def runSeed(g: StdGen, action: Rnd[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #38 (line in Coconut source)
    """
    runSeed :: StdGen -> T a -> a
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(evalRand)(action, g)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSeed)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def print(action: Rnd[T.Any]) -> IO[T.Any]:  #45 (line in Coconut source)
    """
    print :: Show a => T a -> IO ()
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of((bind))(run(action), _print)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(print)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def pick(dist: Dist[T.Any]) -> T.Any:  #52 (line in Coconut source)
    """
    pick :: (Num prob, Ord prob, Random prob) => T prob a -> T a
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getRandomR((0.0, 1.0)), (lambda p: pure(_Dist.selectP(dist, p))))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def above(p: T.Any, action: Rnd[Dist[T.Any]]) -> Rnd[Dist[Select[T.Any]]]:  #59 (line in Coconut source)
    """
    above :: (Num prob, Ord prob, Ord a) => prob -> Distribution prob a -> Distribution prob (Select a)
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_Dist.above, p), action)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def below(p: T.Any, action: Rnd[Dist[T.Any]]) -> Rnd[Dist[Select[T.Any]]]:  #66 (line in Coconut source)
    """
    below :: (Num prob, Ord prob, Ord a) => prob -> Distribution prob a -> Distribution prob (Select a)
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_Dist.below, p), action)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(below)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def dist(actions: _coconut.typing.Iterable[T.Any]) -> T.Any:  #73 (line in Coconut source)
    """
    dist :: (Fractional prob, Ord a) => [T a] -> Distribution prob a
    -- of what some actions give
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of((bind))(sequenceA(list(actions)), (_coconut_base_compose(_Dist.uniform, (_Dist.norm, 0, False), (pure, 0, False))))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dist)  #73 (line in Coconut source)


def change(transition: _coconut.typing.Callable[[T.Any], Dist[T.Any]]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #81 (line in Coconut source)
    """
    change :: (Num prob, Ord prob, Random prob) => Transition prob a -> Change a
    -- picks what each value turns into
    """  #85 (line in Coconut source)
    return _coconut_base_compose(transition, (pick, 0, False))  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(change)  #81 (line in Coconut source)
