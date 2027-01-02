#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2c034890

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Diagrams/Layout/Wrap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Layout.Wrap (the diagrams-contrib package): fills a shape with
diagrams, as text fills a page.

    placed, left = wrapInside(
        p => abs(p.unP.x) < 10 and -10 < p.unP.y <= 0,
        [unitX, unit_Y],        # rows from left to right, and then down
        P(V2(-9, 0)),
        map(alignTL, pictures),
    )
    d = wrapDiagram((placed, left))

Things go as far as they reach from their origins, so they overlap unless those
are at the corners that they start from, as alignTL puts them here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import mconcat  #19 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import envelopeV  #20 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translate  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #22 (line in Coconut source)
from prelude.Linear.Affine import P  #23 (line in Coconut source)
from prelude.Linear.Metric import norm  #24 (line in Coconut source)
from prelude.Linear.Metric import signorm  #24 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def wrapDiagram(wrapped: (_coconut.typing.Tuple[_coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, QDiagram])], T.Any])) -> QDiagram:  #27 (line in Coconut source)
    """
    wrapDiagram :: ([(v n, QDiagram b v n Any)], [QDiagram b v n Any]) -> QDiagram b v n Any
    -- draws what wrapInside or wrapOutside gave, without the diagrams that didn't fit
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([translate(v, d) for v, d in wrapped[0]])  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapDiagram)  #27 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def wrapOutside(  #35 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], bool],  #36 (line in Coconut source)
    axis: _coconut.typing.Sequence[T.Any],  #37 (line in Coconut source)
    start: T.Any,  #38 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> (  #39 (line in Coconut source)
    _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_0])], T.List[_coconut_typevar_A_0]]):  #40 (line in Coconut source)
    """
    wrapOutside
        :: (Enveloped a, V a ~ v, N a ~ n)
        => (Point v n -> Bool) -> [v n] -> Point v n -> [a] -> ([(v n, a)], [a])
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(wrapInside)(_coconut_base_compose(func, ((_coconut.operator.not_), 0, False)), axis, start, xs)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapOutside)  #35 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def wrapInside(  #49 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], bool],  #50 (line in Coconut source)
    axis: _coconut.typing.Sequence[T.Any],  #51 (line in Coconut source)
    start: T.Any,  #52 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> (  #53 (line in Coconut source)
    _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_1])], T.List[_coconut_typevar_A_1]]):  #54 (line in Coconut source)
    """
    wrapInside
        :: (Enveloped a, V a ~ v, N a ~ n)
        => (Point v n -> Bool) -> [v n] -> Point v n -> [a] -> ([(v n, a)], [a])
    -- puts things next to each other in the first direction of axis while all of
    --  their corners are at points where func is True, and then goes back, and on
    --  in the next direction. It results in where each has to be moved, and in
    --  those that are left when one doesn't fit anywhere
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_wrapped)(  #64 (line in Coconut source)
        func, [signorm(v) for v in axis], start.unP, [(0, 0) for _ in axis], list(xs), [])  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapInside)  #49 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _wrapped(  #69 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], bool],  #70 (line in Coconut source)
    axis: T.List[T.Any],  #71 (line in Coconut source)
    start: T.Any,  #72 (line in Coconut source)
    reached: T.List[(_coconut.typing.Tuple[float, float])],  #73 (line in Coconut source)
    xs: T.List[T.Any],  #74 (line in Coconut source)
    done: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> (  #75 (line in Coconut source)
    _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[T.Any, T.Any])], T.List[T.Any]]):  #76 (line in Coconut source)
    """
    reached has where the next thing goes in each direction, and how far those
    before it go, which is where the next row starts.
    """  #80 (line in Coconut source)
    if not xs:  #81 (line in Coconut source)
        return (done, [])  #82 (line in Coconut source)
    x = xs[0]  #83 (line in Coconut source)
    sides = [(envelopeV(-v, x), envelopeV(v, x)) for v in axis]  #84 (line in Coconut source)
    corners = [  #85 (line in Coconut source)
        reduce((_coconut.operator.add), corner, start) for corner in cartesian_product(*sides)]  #86 (line in Coconut source)

    def placed(at: T.List[(_coconut.typing.Tuple[float, float])]) -> T.Any:  #89 (line in Coconut source)
        return reduce((_coconut.operator.add), (v * place for v, (place, _) in zip(axis, at)), start - start)  #90 (line in Coconut source)

    # each way to go on: after everything in some direction, from the start of those before it
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(placed, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "float": lambda: float})  #89 (line in Coconut source)


    places = [  #93 (line in Coconut source)
        [(0, 0),] * i + [(furthest, furthest),] + reached[i + 1:]  #94 (line in Coconut source)
        for i, (_, furthest) in enumerate(reached)]  #95 (line in Coconut source)
    fits = (  #97 (line in Coconut source)
        at for at in places if all((func(P(corner + placed(at))) for corner in corners)))  #98 (line in Coconut source)
    found = next(fits, None)  #100 (line in Coconut source)
    if found is None:  #101 (line in Coconut source)
        return (done, xs)  #102 (line in Coconut source)
    onward = [  #103 (line in Coconut source)
        (place, max(furthest, place + norm(after)))  #104 (line in Coconut source)
        for (place, furthest), (_, after) in zip(found, sides)]  #105 (line in Coconut source)
    return _coconut_tail_call_of(_wrapped)(func, axis, start, onward, xs[1:], done + [(placed(found), x),])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #69 (line in Coconut source)


__all__ = ["wrapDiagram", "wrapInside", "wrapOutside"]  #110 (line in Coconut source)
