#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe284e8fe

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Numeric/Probability/Transition.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Probability.Transition: functions from a value to a distribution of what it turns
into. Qualified, as Trans in Haskell:

    import prelude.Numeric.Probability.Distribution as Dist
    import prelude.Numeric.Probability.Transition as Trans
    from prelude import over

    # a step to either side, or none
    step = Trans.enum([1, 2, 1], [(. - 1), ident, (. + 1)])
    Trans.compose([step] * 10)(0)       # where it is after ten
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

import prelude.Numeric.Probability.Distribution as _Dist  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import either  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #18 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #19 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import Dist  #20 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import norm  #20 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import normP  #20 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Change = _coconut.TypeAliasType("Change", '_coconut.typing.Callable[[T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Change = _coconut_type_alias('Change', '_coconut.typing.Callable[[T.Any], T.Any]', _coconut.globals())  #22 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    Transition = _coconut.TypeAliasType("Transition", '_coconut.typing.Callable[[T.Any], Dist[T.Any]]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Transition = _coconut_type_alias('Transition', '_coconut.typing.Callable[[T.Any], Dist[T.Any]]', _coconut.globals())  #23 (line in Coconut source)



@_coconut_tco  #26 (line in Coconut source)
def id(x: T.Any) -> Dist[T.Any]:  #26 (line in Coconut source)
    """
    id :: Num prob => T prob a
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of(_Dist.certainly)(x)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(id)  #26 (line in Coconut source)


def map(func: Change, transition: Transition) -> Transition:  #33 (line in Coconut source)
    """
    map :: (Num prob, Ord a) => Change a -> T prob a -> T prob a
    """  #36 (line in Coconut source)
    return _coconut_base_compose(transition, (_coconut_partial(_Dist.map, func), 0, False))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #33 (line in Coconut source)


def unfold(dist: Dist[Transition]) -> Transition:  #40 (line in Coconut source)
    """
    unfold :: (Num prob, Ord a) => T prob (T prob a) -> T prob a
    -- whichever of some transitions happens
    """  #44 (line in Coconut source)
    return lambda x: norm(dist.__bind__(lambda transition: transition(x)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #40 (line in Coconut source)


def compose(transitions: _coconut.typing.Iterable[Transition]) -> Transition:  #48 (line in Coconut source)
    """
    compose :: (Num prob, Ord a) => [T prob a] -> T prob a
    -- one after another. The distribution is normalized after each, so
    --  this is much faster than binds are
    """  #53 (line in Coconut source)
    steps = list(transitions)  #54 (line in Coconut source)
    return lambda x: reduce(lambda dist, step: norm(dist.__bind__(step)), steps, _Dist.certainly(x))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #48 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def untilLeft(  #58 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any], Dist[Either[T.Any, T.Any]]],  #59 (line in Coconut source)
    start: Dist[T.Any]  #60 (line in Coconut source)
    ) -> Dist[T.Any]:  #61 (line in Coconut source)
    """
    untilLeft :: (Num prob, Ord a, Ord b) => (a -> T prob (Either b a)) -> T prob a -> T prob b
    -- goes on from each Right until everything is Left. If there's always something that
    --  can go on, that's never, or with floats, once it's so unlikely that it's 0
    """  #66 (line in Coconut source)

    @_coconut_tco  #68 (line in Coconut source)
    def go(final: T.List[(_coconut.typing.Tuple[T.Any, T.Any])], active: Dist[T.Any]) -> Dist[T.Any]:  #68 (line in Coconut source)
        if not active.decons:  #69 (line in Coconut source)
            return _coconut_tail_call_of(Dist)(normP(final))  #70 (line in Coconut source)
        ended, going = partitionEithers([  #71 (line in Coconut source)
            either(lambda l: Left((l, p)), lambda r: Right((r, p)), x)  #72 (line in Coconut source)
            for x, p in norm(active.__bind__(step)).decons  #73 (line in Coconut source)
            if p])  #74 (line in Coconut source)
        return _coconut_tail_call_of(go)(normP(final + list(ended)), Dist(list(going)))  #76 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Dist": lambda: Dist})  #68 (line in Coconut source)


    return _coconut_tail_call_of(go)([], start)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilLeft)  #58 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def fix(  #81 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], ExceptT]], _coconut.typing.Callable[[T.Any], ExceptT]],  #82 (line in Coconut source)
    start: Dist[T.Any]  #83 (line in Coconut source)
    ) -> Dist[T.Any]:  #84 (line in Coconut source)
    """
    fix :: (Num prob, Ord a, Ord b)
        => ((a -> ExceptT a (T prob) b) -> a -> ExceptT a (T prob) b) -> T prob a -> T prob b
    -- a recursive function, which calls the one that it's given for itself
    """  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _coconut_where__step_0(x: T.Any) -> Dist[Either[T.Any, T.Any]]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_Dist._dist(runExceptT(func(throwE)(x))).__fmap__)(_coconut_partial(either, Right, Left))  # NOQA (private)  #91 (line in Coconut source)


    # Changes that happen for certain, or perhaps:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__step_0, None, lambda: {"T": lambda: T, "Dist": lambda: Dist, "Either": lambda: Either})  # NOQA (private)  #91 (line in Coconut source)


    return _coconut_tail_call_of(untilLeft)(_coconut_where__step_0, start)  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fix)  #81 (line in Coconut source)


def apply(change: Change) -> Transition:  #100 (line in Coconut source)
    """
    apply :: Num prob => Change a -> T prob a
    """  #103 (line in Coconut source)
    return _coconut_base_compose(change, (_Dist.certainly, 0, False))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #100 (line in Coconut source)


def maybe(p: T.Any, change: Change) -> Transition:  #107 (line in Coconut source)
    """
    maybe :: Num prob => prob -> Change a -> T prob a
    """  #110 (line in Coconut source)
    return lambda x: _Dist.choose(p, change(x), x)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe)  #107 (line in Coconut source)


def lift(spread: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], Dist[T.Any]], changes: _coconut.typing.Iterable[Change]) -> Transition:  #114 (line in Coconut source)
    """
    lift :: Spread prob a -> SpreadC prob a
    -- one of some changes
    """  #118 (line in Coconut source)
    kept = list(changes)  #119 (line in Coconut source)
    return lambda x: spread([change(x) for change in kept])  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #114 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def uniform(changes: _coconut.typing.Iterable[Change]) -> Transition:  #123 (line in Coconut source)
    """
    uniform :: Fractional prob => SpreadC prob a
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(lift)(_Dist.uniform, changes)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def linear(changes: _coconut.typing.Iterable[Change]) -> Transition:  #130 (line in Coconut source)
    """
    linear :: Fractional prob => SpreadC prob a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(lift)(_Dist.linear, changes)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linear)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def normal(changes: _coconut.typing.Iterable[Change]) -> Transition:  #137 (line in Coconut source)
    """
    normal :: Floating prob => SpreadC prob a
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(lift)(_Dist.normal, changes)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normal)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def enum(ns: _coconut.typing.Iterable[int], changes: _coconut.typing.Iterable[Change]) -> Transition:  #144 (line in Coconut source)
    """
    enum :: RealFloat prob => [Int] -> SpreadC prob a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(lift)(_coconut_partial(_Dist.enum, list(ns)), changes)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def relative(ns: _coconut.typing.Iterable[T.Any], changes: _coconut.typing.Iterable[Change]) -> Transition:  #151 (line in Coconut source)
    """
    relative :: RealFloat prob => [prob] -> SpreadC prob a
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(lift)(_coconut_partial(_Dist.relative, list(ns)), changes)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def liftT(  #158 (line in Coconut source)
    spread: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], Dist[Transition]],  #159 (line in Coconut source)
    transitions: _coconut.typing.Iterable[Transition]  #160 (line in Coconut source)
    ) -> Transition:  #161 (line in Coconut source)
    """
    liftT :: (Num prob, Ord a) => Spread prob (T prob a) -> SpreadT prob a
    -- one of some transitions
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(spread(list(transitions)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftT)  #158 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def uniformT(transitions: _coconut.typing.Iterable[Transition]) -> Transition:  #169 (line in Coconut source)
    """
    uniformT :: (Fractional prob, Ord a) => SpreadT prob a
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(liftT)(_Dist.uniform, transitions)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformT)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def linearT(transitions: _coconut.typing.Iterable[Transition]) -> Transition:  #176 (line in Coconut source)
    """
    linearT :: (Fractional prob, Ord a) => SpreadT prob a
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(liftT)(_Dist.linear, transitions)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearT)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def normalT(transitions: _coconut.typing.Iterable[Transition]) -> Transition:  #183 (line in Coconut source)
    """
    normalT :: (Floating prob, Ord a) => SpreadT prob a
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(liftT)(_Dist.normal, transitions)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalT)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def enumT(ns: _coconut.typing.Iterable[int], transitions: _coconut.typing.Iterable[Transition]) -> Transition:  #190 (line in Coconut source)
    """
    enumT :: (RealFloat prob, Ord a) => [Int] -> SpreadT prob a
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(liftT)(_coconut_partial(_Dist.enum, ns), transitions)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumT)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def relativeT(ns: _coconut.typing.Iterable[T.Any], transitions: _coconut.typing.Iterable[Transition]) -> Transition:  #197 (line in Coconut source)
    """
    relativeT :: (RealFloat prob, Ord a) => [prob] -> SpreadT prob a
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(liftT)(_coconut_partial(_Dist.relative, ns), transitions)  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(relativeT)  #197 (line in Coconut source)
