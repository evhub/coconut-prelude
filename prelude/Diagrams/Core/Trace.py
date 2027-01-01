#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf38660b

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Diagrams/Core/Trace.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Core.Trace (the diagrams-core package): where a line from a point
goes through the edges of things.

    traceP(origin, unitX, circle(2)) == Just(P(V2(-2, 0)))
    rayTraceP(origin, unitX, circle(2))  # Just(P(V2(2.0, 0.0))), nearly

For a type of your own, define __getTrace__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.instances import noInstance  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #16 (line in Coconut source)
from prelude.Diagrams.Core.Transform import TransInv  #17 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #17 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #17 (line in Coconut source)
from prelude.Diagrams.Core.Transform import inv  #17 (line in Coconut source)
from prelude.Linear.Affine import P  #18 (line in Coconut source)
from prelude.Linear.Affine import Point  #18 (line in Coconut source)
from prelude.Linear.Affine import _coconut_op_U2e_U2b_U5e  #19 (line in Coconut source)
from prelude.Linear.V2 import V2  #20 (line in Coconut source)


#: how many times V2(vx, vy) from P(V2(px, py)) each edge is, for each of px, py, vx, and vy
if TYPE_CHECKING:  #24 (line in Coconut source)
    _Hits = _coconut.TypeAliasType("_Hits", '_coconut.typing.Callable[[float, float, float, float], T.List[float]]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _Hits = _coconut_type_alias('_Hits', '_coconut.typing.Callable[[float, float, float, float], T.List[float]]', _coconut.globals())  #24 (line in Coconut source)



class Trace(_coconut.NamedTuple("Trace", [("hits", 'T.Tuple[_Hits, ...]')])):  #27 (line in Coconut source)
    """
    newtype Trace v n
    -- of everything that's in any of its parts
    """  #31 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('hits',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        hits: T.Tuple[_Hits, ...]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hits,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __mappend__(self, other: Trace) -> Trace:  #33 (line in Coconut source)
        return Trace(self.hits + other.hits)  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    def __mempty__() -> Trace:  #36 (line in Coconut source)
        return emptyTrace  #36 (line in Coconut source)


    def _changed(self, func: _coconut.typing.Callable[[_Hits], _Hits]) -> Trace:  #38 (line in Coconut source)
        return (Trace((func(self._all_hits),)) if self.hits else self)  #39 (line in Coconut source)


    def _all_hits(self, px: float, py: float, vx: float, vy: float) -> T.List[float]:  #42 (line in Coconut source)
        return [s for hits in self.hits for s in hits(px, py, vx, vy)]  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __moveOriginTo__(self, p: Point) -> Trace:  #45 (line in Coconut source)
        dx, dy = p.unP  #46 (line in Coconut source)
        return _coconut_tail_call_of(self._changed)(lambda hits: lambda px, py, vx, vy: hits(px + dx, py + dy, vx, vy))  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Trace:  #49 (line in Coconut source)
        i = inv(t)  #50 (line in Coconut source)
        return _coconut_tail_call_of(self._changed)(  #51 (line in Coconut source)
            lambda hits: lambda px, py, vx, vy: hits(  #52 (line in Coconut source)
                i.xx * px + i.xy * py + i.dx,  #53 (line in Coconut source)
                i.yx * px + i.yy * py + i.dy,  #54 (line in Coconut source)
                i.xx * vx + i.xy * vy,  #55 (line in Coconut source)
                i.yx * vx + i.yy * vy))  #56 (line in Coconut source)


    def __getTrace__(self) -> Trace:  #60 (line in Coconut source)
        return self  #60 (line in Coconut source)


    def __repr__(self) -> str:  #62 (line in Coconut source)
        return "<trace>"  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hits',))  #62 (line in Coconut source)

emptyTrace = Trace(())  #65 (line in Coconut source)


def appTrace(trace: Trace, p: Point, v: Vector) -> T.List[float]:  #68 (line in Coconut source)
    """
    appTrace :: Trace v n -> Point v n -> v n -> SortedList n
    -- how many times v from p each edge is, in order
    """  #72 (line in Coconut source)
    return sorted(trace._all_hits(p.unP.x, p.unP.y, v.x, v.y))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appTrace)  #68 (line in Coconut source)


def mkTrace(func: _coconut.typing.Callable[[Point, Vector], _coconut.typing.Iterable[float]]) -> Trace:  #76 (line in Coconut source)
    """
    mkTrace :: (Point v n -> v n -> SortedList n) -> Trace v n
    """  #79 (line in Coconut source)
    return Trace((lambda px, py, vx, vy: list(func(P(V2(px, py)), V2(vx, vy))),))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTrace)  #76 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def getTrace(x: T.Any) -> Trace:  #83 (line in Coconut source)
        """
    getTrace :: Traced a => a -> Trace (V a) (N a)
    """  #83 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TransInv, 'TransInv', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_item_0 = x  #88 (line in Coconut source)
        if _coconut.bool():  #88 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #88 (line in Coconut source)
            return method(_coconut_case_x_0, "__getTrace__")()  #88 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Point, _coconut.typing.cast(Point, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #89 (line in Coconut source)
            return emptyTrace  #89 (line in Coconut source)
        if _coconut.isinstance(x, TransInv):  #90 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #90 (line in Coconut source)
            return getTrace(_coconut_case_x_1)  #90 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #91 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #91 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #91 (line in Coconut source)
            return getTrace([*_coconut_case_xs_0.values(),])  #91 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #92 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_xs_1, (list, set, frozenset)) or _is_plain_tuple(_coconut_case_xs_1):  #92 (line in Coconut source)
            return reduce(lambda x, y: x.__mappend__(y), map(getTrace, _coconut_case_xs_1), emptyTrace)  #93 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #94 (line in Coconut source)
        return noInstance("Traced", _coconut_case_x_2)  #94 (line in Coconut source)


else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Trace'})  #83 (line in Coconut source)
    def getTrace(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """
    getTrace :: Traced a => a -> Trace (V a) (N a)
    """  #83 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #83 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #83 (line in Coconut source)
        while True:  #83 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                    if (defines)(_coconut_match_temp_0, "__getTrace__"):  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    x = _coconut_match_set_name_x  #88 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__getTrace__"))()  #88 (line in Coconut source)

            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)):  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)

                    return emptyTrace  #89 (line in Coconut source)

            if not _coconut_match_check_0:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, TransInv if TYPE_CHECKING or _coconut_type(TransInv) is _coconut_type else _coconut_checkable(TransInv)):  #90 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TransInv, 'TransInv', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_0 = True  #90 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #90 (line in Coconut source)
                            _coconut_match_check_0 = None  #90 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, TransInv, 'TransInv', 1, ())  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)

                    try:  #90 (line in Coconut source)
                        _coconut_tre_check_0 = getTrace is _coconut_recursive_func_0  #90 (line in Coconut source)
                    except _coconut.NameError:  #90 (line in Coconut source)
                        _coconut_tre_check_0 = False  #90 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #90 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #90 (line in Coconut source)
                        continue  #90 (line in Coconut source)
                    else:  #90 (line in Coconut source)
                        return _coconut_tail_call_of(getTrace)(x)  #90 (line in Coconut source)


            if not _coconut_match_check_0:  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #91 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, T.Mapping):  #91 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_4  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #91 (line in Coconut source)

                    try:  #91 (line in Coconut source)
                        _coconut_tre_check_0 = getTrace is _coconut_recursive_func_0  #91 (line in Coconut source)
                    except _coconut.NameError:  #91 (line in Coconut source)
                        _coconut_tre_check_0 = False  #91 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #91 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0([*xs.values(),])  #91 (line in Coconut source)
                        continue  #91 (line in Coconut source)
                    else:  #91 (line in Coconut source)
                        return _coconut_tail_call_of(getTrace)([*xs.values(),])  #91 (line in Coconut source)


            if not _coconut_match_check_0:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #92 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_5  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #92 (line in Coconut source)
                    if (_coconut.isinstance)(xs, (list, set, frozenset)) or _is_plain_tuple(xs):  #92 (line in Coconut source)

                        return reduce(lambda x, y: x.__mappend__(y), map(getTrace, xs), emptyTrace)  #93 (line in Coconut source)
                    else:  #92 (line in Coconut source)
                        _coconut_match_check_0 = False  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Traced", x)  #94 (line in Coconut source)



            if not _coconut_match_check_0:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def getTrace', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #83 (line in Coconut source)
            return None  #83 (line in Coconut source)

    _coconut_recursive_func_0 = getTrace  #83 (line in Coconut source)



@_coconut_tco  #97 (line in Coconut source)
def getRayTrace(x: T.Any) -> Trace:  #97 (line in Coconut source)
    """
    getRayTrace :: Traced a => a -> Trace (V a) (N a)
    -- without what's behind the point
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(getTrace(x)._changed)(  #102 (line in Coconut source)
        lambda hits: lambda px, py, vx, vy: [s for s in hits(px, py, vx, vy) if s >= 0])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRayTrace)  #97 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def traceV(p: Point, v: Vector, x: T.Any) -> Maybe[Vector]:  #107 (line in Coconut source)
    """
    traceV :: Traced a => Point v n -> v n -> a -> Maybe (v n)
    -- the vector from p to the first edge on the line, which can be behind it
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda s: v * s,  #112 (line in Coconut source)
        (listToMaybe)(  #114 (line in Coconut source)
        appTrace(getTrace(x), p, v)))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceV)  #107 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def traceP(p: Point, v: Vector, x: T.Any) -> Maybe[Point]:  #119 (line in Coconut source)
    """
    traceP :: Traced a => Point v n -> v n -> a -> Maybe (Point v n)
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda u: (_coconut_op_U2e_U2b_U5e)(p, u), traceV(p, v, x))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceP)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def maxTraceV(p: Point, v: Vector, x: T.Any) -> Maybe[Vector]:  #126 (line in Coconut source)
    """
    maxTraceV :: Traced a => Point v n -> v n -> a -> Maybe (v n)
    -- the vector from p to the last edge on the line
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(traceV)(p, -v, x)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxTraceV)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def maxTraceP(p: Point, v: Vector, x: T.Any) -> Maybe[Point]:  #134 (line in Coconut source)
    """
    maxTraceP :: Traced a => Point v n -> v n -> a -> Maybe (Point v n)
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(traceP)(p, -v, x)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxTraceP)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def rayTraceV(p: Point, v: Vector, x: T.Any) -> Maybe[Vector]:  #141 (line in Coconut source)
    """
    rayTraceV :: Traced a => Point v n -> v n -> a -> Maybe (v n)
    -- to the first edge that's in the direction of v
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(traceV)(p, v, getRayTrace(x))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rayTraceV)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def rayTraceP(p: Point, v: Vector, x: T.Any) -> Maybe[Point]:  #149 (line in Coconut source)
    """
    rayTraceP :: Traced a => Point v n -> v n -> a -> Maybe (Point v n)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(traceP)(p, v, getRayTrace(x))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rayTraceP)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def maxRayTraceV(p: Point, v: Vector, x: T.Any) -> Maybe[Vector]:  #156 (line in Coconut source)
    """
    maxRayTraceV :: Traced a => Point v n -> v n -> a -> Maybe (v n)
    -- to the last edge that's in the direction of v
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda s: v * s,  #161 (line in Coconut source)
        (listToMaybe)(  #163 (line in Coconut source)
        appTrace(getRayTrace(x), p, v)[::-1]))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxRayTraceV)  #156 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def maxRayTraceP(p: Point, v: Vector, x: T.Any) -> Maybe[Point]:  #168 (line in Coconut source)
    """
    maxRayTraceP :: Traced a => Point v n -> v n -> a -> Maybe (Point v n)
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda u: (_coconut_op_U2e_U2b_U5e)(p, u), maxRayTraceV(p, v, x))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxRayTraceP)  #168 (line in Coconut source)


__all__ = [  #175 (line in Coconut source)
    "Trace",  #176 (line in Coconut source)
    "emptyTrace",  #177 (line in Coconut source)
    "appTrace",  #178 (line in Coconut source)
    "mkTrace",  #179 (line in Coconut source)
    "getTrace",  #180 (line in Coconut source)
    "getRayTrace",  #181 (line in Coconut source)
    "traceV",  #182 (line in Coconut source)
    "traceP",  #183 (line in Coconut source)
    "maxTraceV",  #184 (line in Coconut source)
    "maxTraceP",  #185 (line in Coconut source)
    "rayTraceV",  #186 (line in Coconut source)
    "rayTraceP",  #187 (line in Coconut source)
    "maxRayTraceV",  #188 (line in Coconut source)
    "maxRayTraceP"]  #189 (line in Coconut source)
