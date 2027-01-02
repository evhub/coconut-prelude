#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91615ecd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Geometry/Polygon/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Polygon.Core: polygons, with or without holes, and what can be asked about
them.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from functools import cmp_to_key  #7 (line in Coconut source)

from prelude.base.enum import fromEnum  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Ordering  #10 (line in Coconut source)
from prelude.base.types import compare  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.Ext import Ext  #11 (line in Coconut source)
from prelude.Data.Ext import coreOf  #11 (line in Coconut source)
from prelude.Data.Ext import overCore  #11 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #12 (line in Coconut source)
from prelude.Data.Geometry.Boundary import OnBoundary  #12 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #12 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #12 (line in Coconut source)
from prelude.Data.Geometry.Internal import ClosedLineSegment  #18 (line in Coconut source)
from prelude.Data.Geometry.Internal import LineSegment  #18 (line in Coconut source)
from prelude.Data.Geometry.Internal import Span  #18 (line in Coconut source)
from prelude.Data.Geometry.Internal import Straight  #18 (line in Coconut source)
from prelude.Data.Geometry.Internal import dotted  #18 (line in Coconut source)
from prelude.Data.Geometry.Internal import pointClosestTo  #18 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #26 (line in Coconut source)
from prelude.Data.Geometry.Point import point  #26 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #26 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #26 (line in Coconut source)
from prelude.Data.Geometry.Triangle import Triangle  #27 (line in Coconut source)
from prelude.Data.Geometry.Triangle import onTriangle  #27 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #28 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #29 (line in Coconut source)
from prelude.Data.Range import Closed  #30 (line in Coconut source)
from prelude.Data.Range import Open  #30 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_type_first_Polygon(_coconut.type_first['Polygon']): pass  # pyright: ignore[reportMissingTypeArgument]  #33 (line in Coconut source)
class _coconut_union_Polygon(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_P_0]):  #33 (line in Coconut source)
    """
    data Polygon (t :: PolygonType) p r
      = SimplePolygon (Vertices (Point 2 r :+ p))
      | MultiPolygon (SimplePolygon p r) [SimplePolygon p r]
    -- a polygon, with the points of its outer boundary in counterclockwise order, and maybe
    -- with holes, whose points are in clockwise order. Two are equal even if they start at
    -- different points
    """  #41 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Polygon[_coconut.typing.Any]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Polygon[_coconut.typing.Any]]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('SimplePolygon', 'MultiPolygon')  #33 (line in Coconut source)

    if TYPE_CHECKING:  #52 (line in Coconut source)
        def _rings(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]]) -> _coconut.typing.Sequence[T.Tuple[_coconut_typevar_P_0, ...]]:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            """The points of the outer boundary, and of each hole."""  #52 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #52 (line in Coconut source)
                if _coconut.isinstance(self, SimplePolygon) or _coconut.isinstance(self, MultiPolygon):  #52 (line in Coconut source)
                    pass  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #52 (line in Coconut source)
            if _coconut.isinstance(self, SimplePolygon):  #55 (line in Coconut source)
                ps = self.vertices  #55 (line in Coconut source)
                return [ps,]  #55 (line in Coconut source)
            if _coconut.isinstance(self, MultiPolygon):  #56 (line in Coconut source)
                outer = self.outer  #56 (line in Coconut source)
                holes = self.holes  #56 (line in Coconut source)
                return [ring for part in (outer, *holes) for ring in part._rings()]  #57 (line in Coconut source)

            raise _coconut.NotImplementedError  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[T.Tuple[_coconut_typevar_P_0, ...]]'}, classdict=_coconut.locals())  #52 (line in Coconut source)
        def _rings(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
            """The points of the outer boundary, and of each hole."""  #52 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #52 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #52 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
            if not _coconut_match_check_0:  #55 (line in Coconut source)
                if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SimplePolygon):  #55 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SimplePolygon and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, SimplePolygon, 'SimplePolygon', 1)  #55 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_ps = _coconut_match_temp_1[0]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    ps = _coconut_match_set_name_ps  #55 (line in Coconut source)

                    return [ps,]  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, MultiPolygon):  #56 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is MultiPolygon and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, MultiPolygon, 'MultiPolygon', 2)  #56 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #56 (line in Coconut source)
                            _coconut_match_set_name_outer = _coconut_match_temp_3[0]  #56 (line in Coconut source)
                            _coconut_match_set_name_holes = _coconut_match_temp_3[1]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #56 (line in Coconut source)
                    holes = _coconut_match_set_name_holes  #56 (line in Coconut source)

                    return [ring for part in (outer, *holes) for ring in part._rings()]  #57 (line in Coconut source)


            if _coconut_match_check_0 is False:  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _rings', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)




    def edges(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]]) -> T.List[LineSegment]:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return [LineSegment(Closed(p), Open(q))  #61 (line in Coconut source)
            for ring in self._rings()  #62 (line in Coconut source)
            for p, q in _around(ring)]  #63 (line in Coconut source)


    def _sides(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]]) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
        return [(coreOf(p), coreOf(q)) for ring in self._rings() for p, q in _around(ring)]  #67 (line in Coconut source)


    if TYPE_CHECKING:  #70 (line in Coconut source)
        def __pmap__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Polygon[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #70 (line in Coconut source)
                if _coconut.isinstance(self, SimplePolygon) or _coconut.isinstance(self, MultiPolygon):  #70 (line in Coconut source)
                    pass  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #70 (line in Coconut source)
            if _coconut.isinstance(self, SimplePolygon):  #72 (line in Coconut source)
                ps = self.vertices  #72 (line in Coconut source)
                return SimplePolygon((overCore(func, p) for p in ps))  #72 (line in Coconut source)
            if _coconut.isinstance(self, MultiPolygon):  #73 (line in Coconut source)
                outer = self.outer  #73 (line in Coconut source)
                holes = self.holes  #73 (line in Coconut source)
                return MultiPolygon(  #73 (line in Coconut source)
                    outer.__pmap__(func), (h.__pmap__(func) for h in holes))  #74 (line in Coconut source)

            raise _coconut.NotImplementedError  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'Polygon[T.Any]'}, classdict=_coconut.locals())  #70 (line in Coconut source)
        def __pmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #70 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #70 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
            if not _coconut_match_check_1:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #72 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, SimplePolygon):  #72 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is SimplePolygon and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, SimplePolygon, 'SimplePolygon', 1)  #72 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #72 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_ps = _coconut_match_temp_6[0]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_1 = True  #72 (line in Coconut source)
                if _coconut_match_check_1:  #72 (line in Coconut source)
                    ps = _coconut_match_set_name_ps  #72 (line in Coconut source)
                    func = _coconut_match_set_name_func  #72 (line in Coconut source)

                    return SimplePolygon((overCore(func, p) for p in ps))  #72 (line in Coconut source)

            if not _coconut_match_check_1:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #73 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #73 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, MultiPolygon):  #73 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is MultiPolygon and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, MultiPolygon, 'MultiPolygon', 2)  #73 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #73 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #73 (line in Coconut source)
                            _coconut_match_set_name_outer = _coconut_match_temp_9[0]  #73 (line in Coconut source)
                            _coconut_match_set_name_holes = _coconut_match_temp_9[1]  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_1 = True  #73 (line in Coconut source)
                if _coconut_match_check_1:  #73 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #73 (line in Coconut source)
                    holes = _coconut_match_set_name_holes  #73 (line in Coconut source)
                    func = _coconut_match_set_name_func  #73 (line in Coconut source)

                    return MultiPolygon(  #73 (line in Coconut source)
                        outer.__pmap__(func), (h.__pmap__(func) for h in holes))  #74 (line in Coconut source)


            if _coconut_match_check_1 is False:  #70 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pmap__', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




    def __boundingPoints__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]]) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return self._rings()[0]  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __closestTo__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]], q: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
        if inPolygon(q, self) != Outside():  #80 (line in Coconut source)
            return q  #80 (line in Coconut source)
        return _coconut_tail_call_of(self.__closestOnBoundary__)(q)  #80 (line in Coconut source)


    def __closestOnBoundary__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]], q: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        return min(  #83 (line in Coconut source)
            (pointClosestTo(q, ClosedLineSegment(a, b)) for a, b in self._sides()),  #84 (line in Coconut source)
            key=_coconut_partial(squaredEuclideanDist, q))  #85 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __intersect__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
        if (isinstance)(other, Point):  #90 (line in Coconut source)
            if inPolygon(other, self) != Outside():  #89 (line in Coconut source)
                return other  #89 (line in Coconut source)
            return _coconut_tail_call_of(NoIntersection)()  #89 (line in Coconut source)
        if (isinstance)(other, Straight):  #92 (line in Coconut source)
            return _coconut_tail_call_of(_parts)(other, self, (lambda p: inPolygon(p, self) != Outside()))  #91 (line in Coconut source)
        return None  #88 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __intersectBoundary__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
        if (isinstance)(other, Point):  #98 (line in Coconut source)
            if onBoundary(other, self):  #97 (line in Coconut source)
                return other  #97 (line in Coconut source)
            return _coconut_tail_call_of(NoIntersection)()  #97 (line in Coconut source)
        if (isinstance)(other, Straight):  #100 (line in Coconut source)
            return _coconut_tail_call_of(_parts)(other, self, (lambda p: onBoundary(p, self)))  #99 (line in Coconut source)
        return None  #96 (line in Coconut source)


    def __eq__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
        return ((_coconut.isinstance)(other, (SimplePolygon, MultiPolygon))  #105 (line in Coconut source)
            and len(self._rings()) == len(other._rings())  #106 (line in Coconut source)
            and all(map(_isShiftOf, self._rings(), other._rings())))  #107 (line in Coconut source)


    def __ne__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
        return not self == other  #110 (line in Coconut source)


    def __hash__(self: _coconut.typing.Union[SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)
        return ((hash)(  #116 (line in Coconut source)
            (tuple)(  #115 (line in Coconut source)
            (_coconut.map)(frozenset,  #114 (line in Coconut source)
            self._rings()))))  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Polygon = _coconut.class_named(_coconut_py_str('Polygon'))(_coconut_union_Polygon)  #33 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_tuple_SimplePolygon(_coconut.typing.Tuple['T.Tuple[_coconut_typevar_P_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #43 (line in Coconut source)
        pass  #43 (line in Coconut source)
    class _coconut_data_fields_SimplePolygon(_coconut_type_first_Polygon, _coconut_data_tuple_SimplePolygon[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #43 (line in Coconut source)
        __match_args__ = ('vertices',)  #43 (line in Coconut source)
        def __new__(cls, vertices: 'T.Tuple[_coconut_typevar_P_0, ...]'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def vertices(self) -> 'T.Tuple[_coconut_typevar_P_0, ...]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_SimplePolygon(_coconut.NamedTuple("SimplePolygon", [("vertices", 'T.Tuple[_coconut_typevar_P_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class SimplePolygon(_coconut_union_Polygon[_coconut_typevar_P_0], _coconut_data_fields_SimplePolygon[_coconut_typevar_P_0], _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('vertices',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        vertices: T.Tuple[_coconut_typevar_P_0, ...]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertices,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __new__(cls, vertices: _coconut.typing.Iterable[_coconut_typevar_P_0]) -> Polygon[_coconut_typevar_P_0]:  # type: ignore  #44 (line in Coconut source)
        return makedata(cls, tuple(vertices))  # type: ignore  #44 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertices',))  # type: ignore  #44 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_tuple_MultiPolygon(_coconut.typing.Tuple['Polygon[_coconut_typevar_P_0]', 'T.Tuple[Polygon[_coconut_typevar_P_0], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #46 (line in Coconut source)
        pass  #46 (line in Coconut source)
    class _coconut_data_fields_MultiPolygon(_coconut_type_first_Polygon, _coconut_data_tuple_MultiPolygon[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #46 (line in Coconut source)
        __match_args__ = ('outer', 'holes')  #46 (line in Coconut source)
        def __new__(cls, outer: 'Polygon[_coconut_typevar_P_0]', holes: 'T.Tuple[Polygon[_coconut_typevar_P_0], ...]'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def outer(self) -> 'Polygon[_coconut_typevar_P_0]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def holes(self) -> 'T.Tuple[Polygon[_coconut_typevar_P_0], ...]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    class _coconut_data_fields_MultiPolygon(_coconut.NamedTuple("MultiPolygon", [("outer", 'Polygon[_coconut_typevar_P_0]'), ("holes", 'T.Tuple[Polygon[_coconut_typevar_P_0], ...]')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #46 (line in Coconut source)
        __slots__ = ()  #46 (line in Coconut source)
class MultiPolygon(_coconut_union_Polygon[_coconut_typevar_P_0], _coconut_data_fields_MultiPolygon[_coconut_typevar_P_0], _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('outer', 'holes')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        outer: Polygon[_coconut_typevar_P_0]  #46 (line in Coconut source)
        holes: T.Tuple[Polygon[_coconut_typevar_P_0], ...]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outer, holes,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    def __new__(cls, outer: Polygon[_coconut_typevar_P_0], holes: _coconut.typing.Iterable[Polygon[_coconut_typevar_P_0]]) -> Polygon[_coconut_typevar_P_0]:  # type: ignore  #47 (line in Coconut source)
        return (makedata(cls, outer, tuple(holes)))  # type: ignore  #47 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outer', 'holes'))  # type: ignore  #47 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    _coconut_never_type_Polygon: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_SimplePolygon[_coconut.typing.Any], _coconut_data_tuple_MultiPolygon[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #33 (line in Coconut source)
    Polygon: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Polygon, SimplePolygon[_coconut_typevar_P_0], MultiPolygon[_coconut_typevar_P_0]]  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_Polygon.__union_variants__ = (SimplePolygon, MultiPolygon)  #33 (line in Coconut source)
    _coconut_union_Polygon.__union__ = _coconut_union_Polygon  #33 (line in Coconut source)
    Polygon = _coconut_union_Polygon  #33 (line in Coconut source)

_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #120 (line in Coconut source)

def _around(xs: _coconut.typing.Sequence[_coconut_typevar_X_0]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_X_0])]:  #120 (line in Coconut source)
    return [(xs[i], xs[(i + 1) % len(xs)]) for i in range(len(xs))]  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #120 (line in Coconut source)


def _isShiftOf(  #125 (line in Coconut source)
    xs: T.Tuple[T.Any, ...],  #126 (line in Coconut source)
    ys: T.Tuple[T.Any, ...]  #127 (line in Coconut source)
    ) -> bool:  #128 (line in Coconut source)
    return len(xs) == len(  #128 (line in Coconut source)
        ys  #129 (line in Coconut source)
        ) and (  #130 (line in Coconut source)
        not xs or any((ys[i] == xs[0] and ys[i:] + ys[:i] == xs for i in range(len(ys)))))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isShiftOf)  #125 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _parts(x: T.Any, polygon: Polygon[T.Any], isIn: _coconut.typing.Callable[[T.Any], bool]) -> T.List[T.Any]:  #135 (line in Coconut source)
    """
    The points and line segments that something straight and a polygon (or its boundary) have
    in common, in the direction of what's straight.
    """  #139 (line in Coconut source)
    s = x.__span__()  #140 (line in Coconut source)
    line = Span(s.anchor, s.direction)  #141 (line in Coconut source)
    whole = dotted(s.direction, s.direction)  #142 (line in Coconut source)
    ends = [end for end in (s.low, s.high) if abs(end) != float("inf")]  #143 (line in Coconut source)
    times = sorted({  #144 (line in Coconut source)
            *ends, *(  #146 (line in Coconut source)
                t  #148 (line in Coconut source)
                for a, b in polygon._sides()  #149 (line in Coconut source)
                for t in _times(line, a, b, whole)  #150 (line in Coconut source)
                if s.low <= t <= s.high)})  #151 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(  #155 (line in Coconut source)
        line,  #156 (line in Coconut source)
        [(t, isIn(line.at(t)) and s.has(t)) for t in times],  #157 (line in Coconut source)
        [isIn(line.at(quotient(t + u, 2))) for t, u in zip(times, times[1:])])  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #135 (line in Coconut source)


def _times(line: Span, a: T.Any, b: T.Any, whole: T.Any) -> T.List[T.Any]:  #162 (line in Coconut source)
    """Where a line meets a closed line segment, as multiples of its direction."""  #163 (line in Coconut source)
    from_, to = (  #164 (line in Coconut source)
        line.direction.x * (p.y - line.anchor.y) - line.direction.y * (  #165 (line in Coconut source)
            p.x - line.anchor.x)  #166 (line in Coconut source)
        for p in (a, b))  #168 (line in Coconut source)
    along = lambda p: quotient(dotted(line.direction, p - line.anchor), whole)  #170 (line in Coconut source)
    return (  #171 (line in Coconut source)
        [along(a), along(b)]  #172 (line in Coconut source)
        if from_ == 0 == to  #173 (line in Coconut source)
        else [along(a + (b - a) * quotient(from_, from_ - to)),]  #174 (line in Coconut source)
        if min(from_, to) <= 0 <= max(from_, to)  #175 (line in Coconut source)
        else [])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #162 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    def _joined(line: Span, places: T.List[(_coconut.typing.Tuple[T.Any, bool])], between: T.List[bool]) -> T.List[T.Any]:  #180 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((places,)))  #186 (line in Coconut source)
        if _coconut.isinstance(places, _coconut.abc.Sequence) and _coconut.len(places) == 0:  #186 (line in Coconut source)
            return []  #186 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((places,)))  #187 (line in Coconut source)
        if _coconut.isinstance(places, _coconut.abc.Sequence) and _coconut.len(places) >= 1 and _coconut.bool():  #187 (line in Coconut source)
            _coconut_case_item_0 = places[0]  # pyright: ignore[reportGeneralTypeIssues]  #187 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #187 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #187 (line in Coconut source)
            t = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #187 (line in Coconut source)
            isIn = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #187 (line in Coconut source)
            rest = _coconut.list(places)[1:]  #187 (line in Coconut source)
            size = len([*takewhile(ident, between),])  #188 (line in Coconut source)
            if size == 0:  #189 (line in Coconut source)
                return [*([line.at(t),] if isIn else []), *_joined(line, rest, between[1:])]  #190 (line in Coconut source)
            # Points between parts that are in the polygon can only be missing at the ends.
            last, lastIn = rest[size - 1]  #192 (line in Coconut source)
            return [  #193 (line in Coconut source)
                LineSegment(  #194 (line in Coconut source)
                    (Closed if isIn else Open)(line.at(t)),  #195 (line in Coconut source)
                    (Closed if lastIn else Open)(line.at(last))),  #196 (line in Coconut source)
                *_joined(line, rest[size:], between[size + 1:])]  #198 (line in Coconut source)


        # Making polygons


        raise _coconut.NotImplementedError  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    @_coconut_match_params('2 line, places, between', {"line": 'Span', "places": 'T.List[(_coconut.typing.Tuple[T.Any, bool])]', "between": 'T.List[bool]', "return": 'T.List[T.Any]'})  #180 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        if not _coconut_match_check_2:  #186 (line in Coconut source)
            if _coconut_match_args_len == 3:  #186 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #186 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #186 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #186 (line in Coconut source)

                return []  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("line" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("between" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #187 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("between")  #187 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) >= 1):  #187 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11[0]  #187 (line in Coconut source)
                    _coconut_match_set_name_between = _coconut_match_temp_12  #187 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #187 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_13[0]  #187 (line in Coconut source)
                        _coconut_match_set_name_isIn = _coconut_match_temp_13[1]  #187 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_11)[1:]  #187 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                line = _coconut_match_set_name_line  #187 (line in Coconut source)
                t = _coconut_match_set_name_t  #187 (line in Coconut source)
                isIn = _coconut_match_set_name_isIn  #187 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #187 (line in Coconut source)
                between = _coconut_match_set_name_between  #187 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #187 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(line, [(t, isIn)] + rest, between)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #187 (line in Coconut source)

                size = len([*takewhile(ident, between),])  #188 (line in Coconut source)
                if size == 0:  #189 (line in Coconut source)
                    return [*([line.at(t),] if isIn else []), *_joined(line, rest, between[1:])]  #190 (line in Coconut source)

                last, lastIn = rest[size - 1]  #192 (line in Coconut source)
                return [LineSegment(  #194 (line in Coconut source)
                        (Closed if isIn else Open)(line.at(t)),  #195 (line in Coconut source)
                        (Closed if lastIn else Open)(line.at(last))),  #196 (line in Coconut source)
                    *_joined(line, rest[size:], between[size + 1:])]  #198 (line in Coconut source)






        if _coconut_match_check_2 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #205 (line in Coconut source)

def unsafeFromPoints(points: _coconut.typing.Iterable[_coconut_typevar_P_1]) -> Polygon[_coconut_typevar_P_1]:  #205 (line in Coconut source)
    """
    unsafeFromPoints :: [Point 2 r :+ p] -> SimplePolygon p r
    -- a polygon from points that are already in counterclockwise order, which isn't checked
    """  #209 (line in Coconut source)
    return SimplePolygon(points)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromPoints)  #205 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def fromPoints(points: _coconut.typing.Iterable[_coconut_typevar_P_2]) -> Polygon[_coconut_typevar_P_2]:  #213 (line in Coconut source)
    """
    fromPoints :: (Eq r, Num r) => [Point 2 r :+ p] -> SimplePolygon p r
    -- a polygon from at least three points in either order, whose edges mustn't cross
    """  #217 (line in Coconut source)
    polygon = SimplePolygon(points)  #218 (line in Coconut source)
    if size(polygon) < 3:  #219 (line in Coconut source)
        raise ValueError("a polygon has at least three points")  #220 (line in Coconut source)
    return _coconut_tail_call_of(toCounterClockWiseOrder)(polygon)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPoints)  #213 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #224 (line in Coconut source)

def simpleFromPoints(points: _coconut.typing.Iterable[_coconut_typevar_P_3]) -> Polygon[_coconut_typevar_P_3]:  #224 (line in Coconut source)
    """
    simpleFromPoints :: (Ord r, Fractional r) => [Point 2 r :+ p] -> SimplePolygon p r
    -- the same, but an error if any edges do cross
    """  #228 (line in Coconut source)
    polygon = fromPoints(points)  #229 (line in Coconut source)
    if not isSimple(polygon):  #230 (line in Coconut source)
        raise ValueError("the polygon's edges cross")  #231 (line in Coconut source)
    return polygon  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleFromPoints)  #224 (line in Coconut source)


def isSimple(polygon: Polygon[T.Any]) -> bool:  #235 (line in Coconut source)
    """
    isSimple :: (Ord r, Fractional r) => Polygon p t r -> Bool
    -- whether no edges meet, apart from those next to each other at their common point
    """  #239 (line in Coconut source)
    from prelude.Algorithms.Geometry.LineSegmentIntersection import hasIntersections as _coconut_where_hasIntersections_0  #241 (line in Coconut source)


    # Looking at them


    return not _coconut_where_hasIntersections_0(polygon.edges())  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSimple)  #235 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #247 (line in Coconut source)

def toPoints(polygon: Polygon[_coconut_typevar_P_4]) -> T.List[_coconut_typevar_P_4]:  #247 (line in Coconut source)
    """
    toPoints :: Polygon t p r -> [Point 2 r :+ p]
    -- those of the outer boundary
    """  #251 (line in Coconut source)
    return list(polygon._rings()[0])  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPoints)  #247 (line in Coconut source)


_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #255 (line in Coconut source)

def toVector(polygon: Polygon[_coconut_typevar_P_5]) -> T.Tuple[_coconut_typevar_P_5, ...]:  #255 (line in Coconut source)
    """
    toVector :: Polygon t p r -> Vector (Point 2 r :+ p)
    """  #258 (line in Coconut source)
    return polygon._rings()[0]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toVector)  #255 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #262 (line in Coconut source)

def polygonVertices(polygon: Polygon[_coconut_typevar_P_6]) -> T.List[_coconut_typevar_P_6]:  #262 (line in Coconut source)
    """
    polygonVertices :: Polygon t p r -> NonEmpty (Point 2 r :+ p)
    -- also those of its holes
    """  #266 (line in Coconut source)
    return [p for ring in polygon._rings() for p in ring]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polygonVertices)  #262 (line in Coconut source)


def size(polygon: Polygon[T.Any]) -> int:  #270 (line in Coconut source)
    """
    size :: Polygon t p r -> Int
    -- the number of points, including those of holes
    """  #274 (line in Coconut source)
    return sum(_coconut.map(len, polygon._rings()))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #270 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #278 (line in Coconut source)

def outerBoundary(polygon: Polygon[_coconut_typevar_P_7]) -> Polygon[_coconut_typevar_P_7]:  #278 (line in Coconut source)
    """
    outerBoundary :: Lens' (Polygon t p r) (SimplePolygon p r)
    -- a polygon without its holes
    """  #282 (line in Coconut source)
    return SimplePolygon(polygon._rings()[0])  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerBoundary)  #278 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #286 (line in Coconut source)

def holeList(polygon: Polygon[_coconut_typevar_P_8]) -> T.List[Polygon[_coconut_typevar_P_8]]:  #286 (line in Coconut source)
    """
    holeList :: Polygon t p r -> [Polygon Simple p r]
    """  #289 (line in Coconut source)
    return [SimplePolygon(ring) for ring in polygon._rings()[1:]]  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holeList)  #286 (line in Coconut source)


polygonHoles = holeList  #293 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #296 (line in Coconut source)

def outerVertex(i: int, polygon: Polygon[_coconut_typevar_P_9]) -> _coconut_typevar_P_9:  #296 (line in Coconut source)
    """
    outerVertex :: Int -> Getter (Polygon t p r) (Point 2 r :+ p)
    -- one of the outer boundary's points, counting from 0, and around it again if need be
    """  #300 (line in Coconut source)
    _coconut_where_ring_0 = polygon._rings()[0]  #302 (line in Coconut source)


    return (_coconut_where_ring_0[i % len(_coconut_where_ring_0)])  #301 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerVertex)  #296 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def outerBoundaryEdge(i: int, polygon: Polygon[T.Any]) -> LineSegment:  #305 (line in Coconut source)
    """
    outerBoundaryEdge :: Int -> Polygon t p r -> LineSegment 2 p r
    -- the edge that starts at a point
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(LineSegment)(Closed(outerVertex(i, polygon)), Open(outerVertex(i + 1, polygon)))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerBoundaryEdge)  #305 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def outerBoundaryEdges(polygon: Polygon[T.Any]) -> T.List[LineSegment]:  #313 (line in Coconut source)
    """
    outerBoundaryEdges :: Polygon t p r -> CircularVector (LineSegment 2 p r)
    -- all without their second ends, so that each point is in one of them
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(outerBoundary(polygon).edges)()  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerBoundaryEdges)  #313 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def listEdges(polygon: Polygon[T.Any]) -> T.List[LineSegment]:  #321 (line in Coconut source)
    """
    listEdges :: Polygon t p r -> [LineSegment 2 p r]
    -- also those of its holes
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(polygon.edges)()  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listEdges)  #321 (line in Coconut source)


if TYPE_CHECKING:  #329 (line in Coconut source)
    def _overRings(func: _coconut.typing.Callable[[T.Tuple[T.Any, ...]], _coconut.typing.Iterable[T.Any]], polygon: Polygon[T.Any]) -> Polygon[T.Any]:  #329 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #329 (line in Coconut source)
            if _coconut.isinstance(polygon, SimplePolygon) or _coconut.isinstance(polygon, MultiPolygon):  #329 (line in Coconut source)
                pass  #329 (line in Coconut source)
            else:  #329 (line in Coconut source)
                _coconut.match_must_be_total(polygon)  #329 (line in Coconut source)
        if _coconut.isinstance(polygon, SimplePolygon):  #334 (line in Coconut source)
            ps = polygon.vertices  #334 (line in Coconut source)
            return SimplePolygon(func(ps))  #334 (line in Coconut source)
        if _coconut.isinstance(polygon, MultiPolygon):  #335 (line in Coconut source)
            outer = polygon.outer  #335 (line in Coconut source)
            holes = polygon.holes  #335 (line in Coconut source)
            return MultiPolygon(  #335 (line in Coconut source)
                _overRings(func, outer), (_overRings(func, h) for h in holes))  #336 (line in Coconut source)


        raise _coconut.NotImplementedError  #329 (line in Coconut source)
else:  #329 (line in Coconut source)
    @_coconut_match_params('2 func, polygon', {"func": '_coconut.typing.Callable[[T.Tuple[T.Any, ...]], _coconut.typing.Iterable[T.Any]]', "polygon": 'Polygon[T.Any]', "return": 'Polygon[T.Any]'})  #329 (line in Coconut source)
    def _overRings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #329 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
        if not _coconut_match_check_3:  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #334 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #334 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SimplePolygon):  #334 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is SimplePolygon and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, SimplePolygon, 'SimplePolygon', 1)  #334 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #334 (line in Coconut source)
                        _coconut_match_set_name_ps = _coconut_match_temp_16[0]  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_3 = True  #334 (line in Coconut source)
            if _coconut_match_check_3:  #334 (line in Coconut source)
                func = _coconut_match_set_name_func  #334 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #334 (line in Coconut source)

                return SimplePolygon(func(ps))  #334 (line in Coconut source)

        if not _coconut_match_check_3:  #335 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #335 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #335 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, MultiPolygon):  #335 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is MultiPolygon and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, MultiPolygon, 'MultiPolygon', 2)  #335 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_18[0]  #335 (line in Coconut source)
                        _coconut_match_set_name_holes = _coconut_match_temp_18[1]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_3 = True  #335 (line in Coconut source)
            if _coconut_match_check_3:  #335 (line in Coconut source)
                func = _coconut_match_set_name_func  #335 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #335 (line in Coconut source)
                holes = _coconut_match_set_name_holes  #335 (line in Coconut source)

                return MultiPolygon(  #335 (line in Coconut source)
                    _overRings(func, outer), (_overRings(func, h) for h in holes))  #336 (line in Coconut source)



        if _coconut_match_check_3 is False:  #329 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _overRings', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)




@_coconut_tco  #340 (line in Coconut source)
def withIncidentEdges(polygon: Polygon[T.Any]) -> Polygon[T.Any]:  #340 (line in Coconut source)
    """
    withIncidentEdges :: Polygon t p r -> Polygon t (Two (LineSegment 2 p r)) r
    -- with the edges before and after each point as what's extra about it
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_overRings)(_withEdges, polygon)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withIncidentEdges)  #340 (line in Coconut source)


def _withEdges(ring: T.Tuple[T.Any, ...]) -> _coconut.typing.Iterable[T.Any]:  #348 (line in Coconut source)
    edges = [ClosedLineSegment(p, q) for p, q in _around(ring)]  #349 (line in Coconut source)
    return [Ext(coreOf(p), (edges[i - 1], edges[i])) for i, p in enumerate(ring)]  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withEdges)  #348 (line in Coconut source)


def numberVertices(polygon: Polygon[T.Any]) -> Polygon[T.Any]:  #353 (line in Coconut source)
    """
    numberVertices :: Polygon t p r -> Polygon t (SP Int p) r
    -- with each point's number, from 0, as what's extra about it, or if something already
    -- was, a pair of both. Those of holes go on from the outer boundary's
    """  #358 (line in Coconut source)
    _coconut_where_rings_0 = polygon._rings()  #362 (line in Coconut source)
    _coconut_where_starts_0 = [*scan((_coconut.operator.add), map(len, _coconut_where_rings_0), 0),]  #363 (line in Coconut source)
    _coconut_where_polygons_0 = [  #364 (line in Coconut source)
        SimplePolygon(  #365 (line in Coconut source)
            (Ext(p.core, (i, p.extra)) if (isinstance)(p, Ext) else Ext(p, i)  #366 (line in Coconut source)
            for i, p in enumerate(ring, start)))  #367 (line in Coconut source)
        for start, ring in zip(_coconut_where_starts_0, _coconut_where_rings_0)]  #369 (line in Coconut source)


    # What they measure


    return (  #359 (line in Coconut source)
        _coconut_where_polygons_0[0] if len(_coconut_where_polygons_0) == 1 else MultiPolygon(_coconut_where_polygons_0[0], _coconut_where_polygons_0[1:]))  #360 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(numberVertices)  #353 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def signedArea(polygon: Polygon[T.Any]) -> T.Any:  #376 (line in Coconut source)
    """
    signedArea :: Fractional r => SimplePolygon p r -> r
    -- negative, if the points are in clockwise order
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(quotient)(_doubleArea(polygon._rings()[0]), 2)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signedArea)  #376 (line in Coconut source)


def _doubleArea(ring: _coconut.typing.Sequence[T.Any]) -> T.Any:  #384 (line in Coconut source)
    return sum(  #384 (line in Coconut source)
        (coreOf(p).x * coreOf(q).y - coreOf(q).x * coreOf(p).y for p, q in _around(ring)))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doubleArea)  #384 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def area(polygon: Polygon[T.Any]) -> T.Any:  #389 (line in Coconut source)
    """
    area :: Fractional r => Polygon t p r -> r
    -- without the holes'
    """  #393 (line in Coconut source)
    _coconut_where_areas_0 = [abs(_doubleArea(ring)) for ring in polygon._rings()]  #395 (line in Coconut source)


    return _coconut_tail_call_of(quotient)(_coconut_where_areas_0[0] - sum(_coconut_where_areas_0[1:]), 2)  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(area)  #389 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def centroid(polygon: Polygon[T.Any]) -> T.Any:  #398 (line in Coconut source)
    """
    centroid :: Fractional r => SimplePolygon p r -> Point 2 r
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(point)(*(  #402 (line in Coconut source)
            quotient(  #404 (line in Coconut source)
                sum(  #405 (line in Coconut source)
                    ((along(p) + along(q)) * (p.x * q.y - q.x * p.y)  #406 (line in Coconut source)
                    for p, q in outerBoundary(polygon)._sides())),  #407 (line in Coconut source)
                3 * _doubleArea(polygon._rings()[0]))  #409 (line in Coconut source)
            for along in (((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), ((lambda _coconut_obj: _coconut_obj.y) if TYPE_CHECKING else _coconut.operator.attrgetter("y")))))  #411 (line in Coconut source)


# Their order


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centroid)  #398 (line in Coconut source)


def isCounterClockwise(polygon: Polygon[T.Any]) -> bool:  #419 (line in Coconut source)
    """
    isCounterClockwise :: (Eq r, Num r) => Polygon t p r -> Bool
    """  #422 (line in Coconut source)
    return _doubleArea(polygon._rings()[0]) >= 0  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCounterClockwise)  #419 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #426 (line in Coconut source)

@_coconut_tco  #429 (line in Coconut source)
def reverseOuterBoundary(polygon: Polygon[_coconut_typevar_P_10]) -> Polygon[_coconut_typevar_P_10]:  #426 (line in Coconut source)
    """
    reverseOuterBoundary :: Polygon t p r -> Polygon t p r
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(_withOuter)(SimplePolygon(reversed(polygon._rings()[0])), polygon)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseOuterBoundary)  #426 (line in Coconut source)


if TYPE_CHECKING:  #433 (line in Coconut source)
    _coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #433 (line in Coconut source)
    def _withOuter(outer: Polygon[_coconut_typevar_P_11], polygon: Polygon[_coconut_typevar_P_11]) -> Polygon[_coconut_typevar_P_11]:  #433 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #433 (line in Coconut source)
            if _coconut.isinstance(polygon, MultiPolygon) or _coconut.isinstance(polygon, SimplePolygon):  #433 (line in Coconut source)
                pass  #433 (line in Coconut source)
            else:  #433 (line in Coconut source)
                _coconut.match_must_be_total(polygon)  #433 (line in Coconut source)
        if _coconut.isinstance(polygon, MultiPolygon):  #435 (line in Coconut source)
            holes = polygon.holes  #435 (line in Coconut source)
            return MultiPolygon(outer, holes)  #435 (line in Coconut source)
        if _coconut.isinstance(polygon, SimplePolygon):  #436 (line in Coconut source)
            return outer  #436 (line in Coconut source)


        raise _coconut.NotImplementedError  #433 (line in Coconut source)
else:  #433 (line in Coconut source)
    @_coconut_match_params('2 outer, polygon')  #433 (line in Coconut source)
    def _withOuter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #433 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #433 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #433 (line in Coconut source)
        if not _coconut_match_check_4:  #435 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("outer" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, MultiPolygon):  #435 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is MultiPolygon and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, MultiPolygon, 'MultiPolygon', 2)  #435 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_holes = _coconut_match_temp_20[1]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_4 = True  #435 (line in Coconut source)
            if _coconut_match_check_4:  #435 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #435 (line in Coconut source)
                holes = _coconut_match_set_name_holes  #435 (line in Coconut source)

                return MultiPolygon(outer, holes)  #435 (line in Coconut source)

        if not _coconut_match_check_4:  #436 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("outer" not in _coconut_match_kwargs):  #436 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_args[0]  #436 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #436 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, SimplePolygon):  #436 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is SimplePolygon and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, SimplePolygon, 'SimplePolygon', 1)  #436 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #436 (line in Coconut source)
                        if not _coconut_match_kwargs:  #436 (line in Coconut source)
                            _coconut_match_check_4 = True  #436 (line in Coconut source)
            if _coconut_match_check_4:  #436 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #436 (line in Coconut source)

                return outer  #436 (line in Coconut source)



        if _coconut_match_check_4 is False:  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _withOuter[P]', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)




_coconut_typevar_P_12 = _coconut.typing.TypeVar("_coconut_typevar_P_12", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def toClockwiseOrder(polygon: Polygon[_coconut_typevar_P_12]) -> Polygon[_coconut_typevar_P_12]:  #439 (line in Coconut source)
    """
    toClockwiseOrder :: (Eq r, Num r) => Polygon t p r -> Polygon t p r
    -- with the outer boundary in clockwise order, and holes counterclockwise
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(_ordered)(False, polygon)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toClockwiseOrder)  #439 (line in Coconut source)


_coconut_typevar_P_13 = _coconut.typing.TypeVar("_coconut_typevar_P_13", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #452 (line in Coconut source)
def toCounterClockWiseOrder(polygon: Polygon[_coconut_typevar_P_13]) -> Polygon[_coconut_typevar_P_13]:  #447 (line in Coconut source)
    """
    toCounterClockWiseOrder :: (Eq r, Num r) => Polygon t p r -> Polygon t p r
    -- with the outer boundary in counterclockwise order, and holes clockwise, as all of
    -- these functions expect them
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(_ordered)(True, polygon)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toCounterClockWiseOrder)  #447 (line in Coconut source)


if TYPE_CHECKING:  #456 (line in Coconut source)
    _coconut_typevar_P_14 = _coconut.typing.TypeVar("_coconut_typevar_P_14", infer_variance=True)  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def _ordered(ccw: bool, polygon: Polygon[_coconut_typevar_P_14]) -> Polygon[_coconut_typevar_P_14]:  #456 (line in Coconut source)

        if _coconut.isinstance(polygon, MultiPolygon):  #458 (line in Coconut source)
            outer = polygon.outer  #458 (line in Coconut source)
            holes = polygon.holes  #458 (line in Coconut source)
            return MultiPolygon(  #458 (line in Coconut source)
                _ordered(ccw, outer), (_ordered(not ccw, h) for h in holes))  #459 (line in Coconut source)
        return (  #461 (line in Coconut source)
            polygon if isCounterClockwise(polygon) == ccw else reverseOuterBoundary(polygon))  #462 (line in Coconut source)


else:  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    @_coconut_match_params('0 ccw, polygon', {"ccw": 'bool'})  #456 (line in Coconut source)
    def _ordered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #456 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #456 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #456 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #456 (line in Coconut source)
        if not _coconut_match_check_5:  #458 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ccw" not in _coconut_match_kwargs):  #458 (line in Coconut source)
                _coconut_match_set_name_ccw = _coconut_match_args[0]  #458 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #458 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, MultiPolygon):  #458 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is MultiPolygon and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, MultiPolygon, 'MultiPolygon', 2)  #458 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #458 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_24[0]  #458 (line in Coconut source)
                        _coconut_match_set_name_holes = _coconut_match_temp_24[1]  #458 (line in Coconut source)
                        if not _coconut_match_kwargs:  #458 (line in Coconut source)
                            _coconut_match_check_5 = True  #458 (line in Coconut source)
            if _coconut_match_check_5:  #458 (line in Coconut source)
                ccw = _coconut_match_set_name_ccw  #458 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #458 (line in Coconut source)
                holes = _coconut_match_set_name_holes  #458 (line in Coconut source)

                return MultiPolygon(  #458 (line in Coconut source)
                    _ordered(ccw, outer), (_ordered(not ccw, h) for h in holes))  #459 (line in Coconut source)

        if not _coconut_match_check_5:  #461 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ccw" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("polygon" in _coconut_match_kwargs)):  #461 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ccw")  #461 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("polygon")  #461 (line in Coconut source)
                _coconut_match_set_name_ccw = _coconut_match_temp_25  #461 (line in Coconut source)
                _coconut_match_set_name_polygon = _coconut_match_temp_26  #461 (line in Coconut source)
                if not _coconut_match_kwargs:  #461 (line in Coconut source)
                    _coconut_match_check_5 = True  #461 (line in Coconut source)
            if _coconut_match_check_5:  #461 (line in Coconut source)
                ccw = _coconut_match_set_name_ccw  #461 (line in Coconut source)
                polygon = _coconut_match_set_name_polygon  #461 (line in Coconut source)

                if isCounterClockwise(polygon) == ccw:  #462 (line in Coconut source)
                    return polygon  #462 (line in Coconut source)
                return _coconut_tail_call_of(reverseOuterBoundary)(polygon)  #462 (line in Coconut source)



        if _coconut_match_check_5 is False:  #456 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ordered[P]', _coconut_match_args, _coconut_match_kwargs)  #456 (line in Coconut source)




_coconut_typevar_P_15 = _coconut.typing.TypeVar("_coconut_typevar_P_15", infer_variance=True)  #466 (line in Coconut source)

@_coconut_tco  #470 (line in Coconut source)
def rotateLeft(n: int, polygon: Polygon[_coconut_typevar_P_15]) -> Polygon[_coconut_typevar_P_15]:  #466 (line in Coconut source)
    """
    rotateLeft :: Int -> SimplePolygon p r -> SimplePolygon p r
    -- the same polygon, but starting that many points earlier
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(rotateRight)(-n, polygon)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateLeft)  #466 (line in Coconut source)


_coconut_typevar_P_16 = _coconut.typing.TypeVar("_coconut_typevar_P_16", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def rotateRight(n: int, polygon: Polygon[_coconut_typevar_P_16]) -> Polygon[_coconut_typevar_P_16]:  #474 (line in Coconut source)
    """
    rotateRight :: Int -> SimplePolygon p r -> SimplePolygon p r
    -- the same polygon, but starting that many points later
    """  #478 (line in Coconut source)
    _coconut_where_ring_1 = polygon._rings()[0]  #480 (line in Coconut source)
    _coconut_where_i_0 = n % len(_coconut_where_ring_1)  #481 (line in Coconut source)


    return _coconut_tail_call_of(_withOuter)(SimplePolygon((*_coconut_where_ring_1[_coconut_where_i_0:], *_coconut_where_ring_1[:_coconut_where_i_0])), polygon)  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateRight)  #474 (line in Coconut source)


_coconut_typevar_P_17 = _coconut.typing.TypeVar("_coconut_typevar_P_17", infer_variance=True)  #484 (line in Coconut source)

@_coconut_tco  #488 (line in Coconut source)
def findRotateTo(pred: _coconut.typing.Callable[[_coconut_typevar_P_17], bool], polygon: Polygon[_coconut_typevar_P_17]) -> Maybe[Polygon[_coconut_typevar_P_17]]:  #484 (line in Coconut source)
    """
    findRotateTo :: (Point 2 r :+ p -> Bool) -> SimplePolygon p r -> Maybe (SimplePolygon p r)
    -- the same polygon, but starting at the first point for which something is true
    """  #488 (line in Coconut source)
    _coconut_where_found_0 = [i for i, p in enumerate(polygon._rings()[0]) if pred(p)]  #490 (line in Coconut source)


    if _coconut_where_found_0:  #489 (line in Coconut source)
        return _coconut_tail_call_of(Just)(rotateRight(_coconut_where_found_0[0], polygon))  #489 (line in Coconut source)
    return nothing  #489 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findRotateTo)  #484 (line in Coconut source)


_coconut_typevar_P_18 = _coconut.typing.TypeVar("_coconut_typevar_P_18", infer_variance=True)  #493 (line in Coconut source)

def maximumVertexBy(cmp: _coconut.typing.Callable[[_coconut_typevar_P_18, _coconut_typevar_P_18], Ordering], polygon: Polygon[_coconut_typevar_P_18]) -> _coconut_typevar_P_18:  #493 (line in Coconut source)
    """
    maximumVertexBy :: (Point 2 r :+ p -> Point 2 r :+ p -> Ordering) -> Polygon t p r -> Point 2 r :+ p
    """  #496 (line in Coconut source)
    return max(polygonVertices(polygon), key=_keyOf(cmp))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumVertexBy)  #493 (line in Coconut source)


_coconut_typevar_P_19 = _coconut.typing.TypeVar("_coconut_typevar_P_19", infer_variance=True)  #500 (line in Coconut source)

def minimumVertexBy(cmp: _coconut.typing.Callable[[_coconut_typevar_P_19, _coconut_typevar_P_19], Ordering], polygon: Polygon[_coconut_typevar_P_19]) -> _coconut_typevar_P_19:  #500 (line in Coconut source)
    """
    minimumVertexBy :: (Point 2 r :+ p -> Point 2 r :+ p -> Ordering) -> Polygon t p r -> Point 2 r :+ p
    """  #503 (line in Coconut source)
    return min(polygonVertices(polygon), key=_keyOf(cmp))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumVertexBy)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def _keyOf(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #507 (line in Coconut source)
    return _coconut_tail_call_of(cmp_to_key)(  #507 (line in Coconut source)
        lambda p, q: fromEnum(cmp(p, q)) - 1)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyOf)  #507 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def cmpExtreme(u: T.Any, p: T.Any, q: T.Any) -> Ordering:  #512 (line in Coconut source)
    """
    cmpExtreme :: (Num r, Ord r) => Vector 2 r -> Point 2 r :+ p -> Point 2 r :+ q -> Ordering
    -- which of two points is farther in a direction
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(compare)(dotted(u, coreOf(p) - coreOf(q)), 0)  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmpExtreme)  #512 (line in Coconut source)


_coconut_typevar_P_20 = _coconut.typing.TypeVar("_coconut_typevar_P_20", infer_variance=True)  #520 (line in Coconut source)

def extremesLinear(u: T.Any, polygon: Polygon[_coconut_typevar_P_20]) -> (_coconut.typing.Tuple[_coconut_typevar_P_20, _coconut_typevar_P_20]):  #520 (line in Coconut source)
    """
    extremesLinear :: (Ord r, Num r) => Vector 2 r -> Polygon t p r -> (Point 2 r :+ p, Point 2 r :+ p)
    -- the points that are the least and the most far in a direction
    """  #524 (line in Coconut source)
    return (  #525 (line in Coconut source)
        minimumVertexBy(_coconut_partial(cmpExtreme, u), outerBoundary(polygon)),  #526 (line in Coconut source)
        maximumVertexBy(_coconut_partial(cmpExtreme, u), outerBoundary(polygon)))  #527 (line in Coconut source)


# Points in them


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extremesLinear)  #520 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def inPolygon(q: T.Any, polygon: Polygon[T.Any]) -> PointLocationResult:  #534 (line in Coconut source)
    """
    inPolygon :: (Fractional r, Ord r) => Point 2 r -> Polygon t p r -> PointLocationResult
    -- where a point is. What's in a hole is outside, and a hole's edges are on the boundary
    """  #538 (line in Coconut source)
    p = coreOf(q)  #539 (line in Coconut source)
    sides = polygon._sides()  #540 (line in Coconut source)
    if any(  #543 (line in Coconut source)
            (min(a.y, b.y) <= p.y <= max(a.y, b.y)  #544 (line in Coconut source)
            and min(a.x, b.x) <= p.x <= max(a.x, b.x)  #545 (line in Coconut source)
            and turn(a, b, p) == 0  #546 (line in Coconut source)
            for a, b in sides)):  #547 (line in Coconut source)
        return _coconut_tail_call_of(OnBoundary)()  #542 (line in Coconut source)
    if sum(  #550 (line in Coconut source)
            ((a.y > p.y) != (b.y > p.y) and (turn(a, b, p) > 0) == (b.y > a.y)  #551 (line in Coconut source)
            for a, b in sides)) % 2 == 1:  #552 (line in Coconut source)
        return _coconut_tail_call_of(Inside)()  #549 (line in Coconut source)
    return _coconut_tail_call_of(Outside)()  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inPolygon)  #534 (line in Coconut source)


def insidePolygon(q: T.Any, polygon: Polygon[T.Any]) -> bool:  #560 (line in Coconut source)
    """
    insidePolygon :: (Fractional r, Ord r) => Point 2 r -> Polygon t p r -> Bool
    -- whether a point is inside, and not on the boundary
    """  #564 (line in Coconut source)
    return inPolygon(q, polygon) == Inside()  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insidePolygon)  #560 (line in Coconut source)


def onBoundary(q: T.Any, polygon: Polygon[T.Any]) -> bool:  #568 (line in Coconut source)
    """
    onBoundary :: (Num r, Ord r) => Point 2 r -> Polygon t p r -> Bool
    """  #571 (line in Coconut source)
    return inPolygon(q, polygon) == OnBoundary()  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onBoundary)  #568 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def pickPoint(polygon: Polygon[T.Any]) -> T.Any:  #575 (line in Coconut source)
    """
    pickPoint :: (Ord r, Fractional r) => Polygon p t r -> Point 2 r
    -- some point that's inside
    """  #579 (line in Coconut source)
    _coconut_where_points_0 = [coreOf(p) for p in toPoints(polygon)]  #585 (line in Coconut source)


    if isTriangle(polygon):  #582 (line in Coconut source)
        return _coconut_tail_call_of(point)(*(quotient(sum(xs), 3) for xs in zip(*(p._coords() for p in _coconut_where_points_0))))  #581 (line in Coconut source)
    return _coconut_tail_call_of(_middle)(findDiagonal(polygon))  #583 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pickPoint)  #575 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def _middle(s: LineSegment) -> T.Any:  #588 (line in Coconut source)
    return _coconut_tail_call_of(s.__span__().at)(quotient(1, 2))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_middle)  #588 (line in Coconut source)


def isTriangle(polygon: Polygon[T.Any]) -> bool:  #591 (line in Coconut source)
    """
    isTriangle :: Polygon p t r -> Bool
    """  #594 (line in Coconut source)
    return size(polygon) == 3  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTriangle)  #591 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def findDiagonal(polygon: Polygon[T.Any]) -> LineSegment:  #598 (line in Coconut source)
    """
    findDiagonal :: (Ord r, Fractional r) => Polygon t p r -> LineSegment 2 p r
    -- a line segment between two of the points of a polygon with more than three, that's
    -- inside of it
    """  #603 (line in Coconut source)
    _coconut_where_ring_2 = polygon._rings()[0]  #607 (line in Coconut source)
    _coconut_where_i_1 = min(range(len(_coconut_where_ring_2)), key=(lambda j: coreOf(_coconut_where_ring_2[j])))  #608 (line in Coconut source)
    _coconut_where_v_0, _coconut_where_before_0, _coconut_where_after_0 = _coconut_where_ring_2[_coconut_where_i_1], _coconut_where_ring_2[_coconut_where_i_1 - 1], _coconut_where_ring_2[(_coconut_where_i_1 + 1) % len(_coconut_where_ring_2)]  #609 (line in Coconut source)
    _coconut_where_inEar_0 = [  #610 (line in Coconut source)
        (abs(turn(_coconut_where_before_0, _coconut_where_after_0, p)), p)  #611 (line in Coconut source)
        for p in polygonVertices(polygon)  #612 (line in Coconut source)
        if not any((p is q for q in (_coconut_where_v_0, _coconut_where_before_0, _coconut_where_after_0)))  #613 (line in Coconut source)
        and onTriangle(p, Triangle(_coconut_where_before_0, _coconut_where_v_0, _coconut_where_after_0))]  #614 (line in Coconut source)
    _coconut_where_farthest_0 = max(_coconut_where_inEar_0, key=_coconut.operator.itemgetter((0))) if _coconut_where_inEar_0 else (0, _coconut_where_v_0)  #616 (line in Coconut source)


    # The angles at their points


    if _coconut_where_inEar_0:  #605 (line in Coconut source)
        return _coconut_tail_call_of(ClosedLineSegment)(_coconut_where_v_0, _coconut_where_farthest_0[1])  #605 (line in Coconut source)
    return _coconut_tail_call_of(ClosedLineSegment)(_coconut_where_before_0, _coconut_where_after_0)  #605 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findDiagonal)  #598 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def _turnAt(ring: _coconut.typing.Sequence[T.Any], i: int) -> T.Any:  #622 (line in Coconut source)
    return _coconut_tail_call_of(turn)(  #622 (line in Coconut source)
        ring[i - 1], ring[i], ring[(i + 1) % len(ring)])  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turnAt)  #622 (line in Coconut source)


def isReflexVertex(i: int, polygon: Polygon[T.Any]) -> bool:  #627 (line in Coconut source)
    """
    isReflexVertex :: (Ord r, Num r) => Int -> Polygon Simple p r -> Bool
    -- whether the angle inside, at one of the points, is more than 180 degrees
    """  #631 (line in Coconut source)
    return _turnAt(polygon._rings()[0], i) < 0  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isReflexVertex)  #627 (line in Coconut source)


def isConvexVertex(i: int, polygon: Polygon[T.Any]) -> bool:  #635 (line in Coconut source)
    """
    isConvexVertex :: (Ord r, Num r) => Int -> Polygon Simple p r -> Bool
    -- whether it's at most 180 degrees
    """  #639 (line in Coconut source)
    return not isReflexVertex(i, polygon)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConvexVertex)  #635 (line in Coconut source)


def isStrictlyConvexVertex(i: int, polygon: Polygon[T.Any]) -> bool:  #643 (line in Coconut source)
    """
    isStrictlyConvexVertex :: (Ord r, Num r) => Int -> Polygon t p r -> Bool
    -- whether it's less than 180 degrees
    """  #647 (line in Coconut source)
    return _turnAt(polygon._rings()[0], i) > 0  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isStrictlyConvexVertex)  #643 (line in Coconut source)


_coconut_typevar_P_21 = _coconut.typing.TypeVar("_coconut_typevar_P_21", infer_variance=True)  #651 (line in Coconut source)

def _verticesWhere(pred: _coconut.typing.Callable[[T.Any], bool], polygon: Polygon[_coconut_typevar_P_21]) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_P_21])]:  #651 (line in Coconut source)
    _coconut_where_rings_1 = polygon._rings()  #658 (line in Coconut source)
    _coconut_where_starts_1 = [*scan((_coconut.operator.add), map(len, _coconut_where_rings_1), 0),]  #659 (line in Coconut source)


    return [  #652 (line in Coconut source)
        (start + i, p)  #653 (line in Coconut source)
        for start, ring in zip(_coconut_where_starts_1, _coconut_where_rings_1)  #654 (line in Coconut source)
        for i, p in enumerate(ring)  #655 (line in Coconut source)
        if pred(_turnAt(ring, i))]  #656 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_verticesWhere)  #651 (line in Coconut source)


_coconut_typevar_P_22 = _coconut.typing.TypeVar("_coconut_typevar_P_22", infer_variance=True)  #662 (line in Coconut source)

@_coconut_tco  #667 (line in Coconut source)
def reflexVertices(polygon: Polygon[_coconut_typevar_P_22]) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_P_22])]:  #662 (line in Coconut source)
    """
    reflexVertices :: (Ord r, Num r) => Polygon t p r -> [Int :+ (Point 2 r :+ p)]
    -- the points where the angle inside is more than 180 degrees, with their numbers (as
    -- from numberVertices)
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(_verticesWhere)((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), polygon)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexVertices)  #662 (line in Coconut source)


_coconut_typevar_P_23 = _coconut.typing.TypeVar("_coconut_typevar_P_23", infer_variance=True)  #671 (line in Coconut source)

@_coconut_tco  #674 (line in Coconut source)
def convexVertices(polygon: Polygon[_coconut_typevar_P_23]) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_P_23])]:  #671 (line in Coconut source)
    """
    convexVertices :: (Ord r, Num r) => Polygon t p r -> [Int :+ (Point 2 r :+ p)]
    """  #674 (line in Coconut source)
    return _coconut_tail_call_of(_verticesWhere)((_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ())), polygon)  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convexVertices)  #671 (line in Coconut source)


_coconut_typevar_P_24 = _coconut.typing.TypeVar("_coconut_typevar_P_24", infer_variance=True)  #678 (line in Coconut source)

@_coconut_tco  #681 (line in Coconut source)
def strictlyConvexVertices(polygon: Polygon[_coconut_typevar_P_24]) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_P_24])]:  #678 (line in Coconut source)
    """
    strictlyConvexVertices :: (Ord r, Num r) => Polygon t p r -> [Int :+ (Point 2 r :+ p)]
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(_verticesWhere)((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), polygon)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strictlyConvexVertices)  #678 (line in Coconut source)


__all__ = [  #685 (line in Coconut source)
    "area",  #686 (line in Coconut source)
    "centroid",  #687 (line in Coconut source)
    "cmpExtreme",  #688 (line in Coconut source)
    "convexVertices",  #689 (line in Coconut source)
    "extremesLinear",  #690 (line in Coconut source)
    "findDiagonal",  #691 (line in Coconut source)
    "findRotateTo",  #692 (line in Coconut source)
    "fromPoints",  #693 (line in Coconut source)
    "holeList",  #694 (line in Coconut source)
    "inPolygon",  #695 (line in Coconut source)
    "insidePolygon",  #696 (line in Coconut source)
    "isConvexVertex",  #697 (line in Coconut source)
    "isCounterClockwise",  #698 (line in Coconut source)
    "isReflexVertex",  #699 (line in Coconut source)
    "isSimple",  #700 (line in Coconut source)
    "isStrictlyConvexVertex",  #701 (line in Coconut source)
    "isTriangle",  #702 (line in Coconut source)
    "listEdges",  #703 (line in Coconut source)
    "maximumVertexBy",  #704 (line in Coconut source)
    "minimumVertexBy",  #705 (line in Coconut source)
    "MultiPolygon",  #706 (line in Coconut source)
    "numberVertices",  #707 (line in Coconut source)
    "onBoundary",  #708 (line in Coconut source)
    "outerBoundary",  #709 (line in Coconut source)
    "outerBoundaryEdge",  #710 (line in Coconut source)
    "outerBoundaryEdges",  #711 (line in Coconut source)
    "outerVertex",  #712 (line in Coconut source)
    "pickPoint",  #713 (line in Coconut source)
    "Polygon",  #714 (line in Coconut source)
    "polygonHoles",  #715 (line in Coconut source)
    "polygonVertices",  #716 (line in Coconut source)
    "reflexVertices",  #717 (line in Coconut source)
    "reverseOuterBoundary",  #718 (line in Coconut source)
    "rotateLeft",  #719 (line in Coconut source)
    "rotateRight",  #720 (line in Coconut source)
    "signedArea",  #721 (line in Coconut source)
    "simpleFromPoints",  #722 (line in Coconut source)
    "SimplePolygon",  #723 (line in Coconut source)
    "size",  #724 (line in Coconut source)
    "strictlyConvexVertices",  #725 (line in Coconut source)
    "toClockwiseOrder",  #726 (line in Coconut source)
    "toCounterClockWiseOrder",  #727 (line in Coconut source)
    "toPoints",  #728 (line in Coconut source)
    "toVector",  #729 (line in Coconut source)
    "unsafeFromPoints",  #730 (line in Coconut source)
    "withIncidentEdges"]  #731 (line in Coconut source)
