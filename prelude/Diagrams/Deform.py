#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba13e2a0

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/Diagrams/Deform.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Deform (the diagrams-lib package): changing paths by functions that
aren't linear, such as projections.

    stroke(deform(Deformation(p => p2(p.unP.x, p.unP.y + sin(p.unP.x))), hrule(10)))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import dot  #10 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #11 (line in Coconut source)
from prelude.Diagrams.Core.Transform import papply  #11 (line in Coconut source)
from prelude.Diagrams.Located import Located  #12 (line in Coconut source)
from prelude.Diagrams.Parametric import atParam  #13 (line in Coconut source)
from prelude.Diagrams.Parametric import splitAtParam  #13 (line in Coconut source)
from prelude.Diagrams.Path import Path  #14 (line in Coconut source)
from prelude.Diagrams.Path import toPath  #14 (line in Coconut source)
from prelude.Diagrams.Segment import FCubic  #15 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #15 (line in Coconut source)
from prelude.Diagrams.Segment import FLinear  #15 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #16 (line in Coconut source)
from prelude.Diagrams.Trail import fixTrail  #16 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #16 (line in Coconut source)
from prelude.Diagrams.Trail import isLoop  #16 (line in Coconut source)
from prelude.Diagrams.Trail import trailVertices  #16 (line in Coconut source)
from prelude.Diagrams.Trail import unfixTrail  #16 (line in Coconut source)
from prelude.Linear.Affine import Point  #24 (line in Coconut source)
from prelude.Linear.Metric import distance  #25 (line in Coconut source)


class Deformation(_coconut.NamedTuple("Deformation", [("func", '_coconut.typing.Callable[[Point], Point]')])):  #28 (line in Coconut source)
    """
    newtype Deformation v u n = Deformation (Point v n -> Point u n)
    -- a Monoid, in which the second one of a <> b comes first
    """  #32 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('func',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        func: _coconut.typing.Callable[[Point], Point]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __mappend__(self, other: Deformation) -> Deformation:  #34 (line in Coconut source)
        return Deformation(  #34 (line in Coconut source)
            (dot)(self.func, other.func))  #35 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __mempty__() -> Deformation:  #39 (line in Coconut source)
        return Deformation(ident)  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #39 (line in Coconut source)

def asDeformation(t: Transformation) -> Deformation:  #42 (line in Coconut source)
    """
    asDeformation :: Transformation v n -> Deformation v v n
    """  #45 (line in Coconut source)
    return Deformation(_coconut_partial(papply, t))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asDeformation)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def deform(d: Deformation, x: T.Any) -> T.Any:  #49 (line in Coconut source)
    """
    deform :: Deformable a b => Deformation (V a) (V b) (N a) -> a -> b
    -- a point, a Located trail, or anything that's a path; each curve is
    --  split up until it's close enough to what it should be, which is a
    --  hundredth of the size of its trail
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(_deformed)(None, d, x)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deform)  #49 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def deform_(eps: float, d: Deformation, x: T.Any) -> T.Any:  #59 (line in Coconut source)
    """
    deform' :: Deformable a b => N a -> Deformation (V a) (V b) (N a) -> a -> b
    -- where eps is what's close enough
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_deformed)(eps, d, x)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deform_)  #59 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def _deformed(eps: _coconut.typing.Optional[float], d: Deformation, x: T.Any) -> T.Any:  #67 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_item_0 = x  #69 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Point, _coconut.typing.cast(Point, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #69 (line in Coconut source)
        if _coconut.isinstance(d, Deformation) and _coconut.bool():  #69 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #69 (line in Coconut source)
            func = d.func  #69 (line in Coconut source)
            _coconut_case_p_0 = _coconut_case_item_0  #69 (line in Coconut source)
            return func(_coconut_case_p_0)  #69 (line in Coconut source)
        _coconut_case_item_1 = x  #70 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Trail, _coconut.typing.cast(Trail, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #70 (line in Coconut source)
        if eps is None and _coconut.bool():  #70 (line in Coconut source)
            _coconut_case_d_0 = _coconut_case_x_0 = _coconut_sentinel  #70 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Located)  #70 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(_coconut_case_item_1))[1]  #70 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #70 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(Located)(_coconut_case_item_1))[0]  #70 (line in Coconut source)
            _coconut_case_trail_0 = _coconut_case_item_2  #70 (line in Coconut source)
            return _deformed(0.01 * max((distance(p.unP, start.unP) for p in trailVertices(_coconut_case_x_0))), _coconut_case_d_0, _coconut_case_x_0)  #71 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Trail, _coconut.typing.cast(Trail, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #72 (line in Coconut source)
        if _coconut.isinstance(x, Located) and _coconut.bool():  #72 (line in Coconut source)
            _coconut_case_eps_0 = _coconut_case_d_1 = _coconut_case_x_1 = _coconut_sentinel  #72 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(x))[1]  #72 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_2)  #72 (line in Coconut source)
            _coconut_case_trail_1 = _coconut_case_item_3  #72 (line in Coconut source)
            line = unfixTrail([  #73 (line in Coconut source)
                    piece  #75 (line in Coconut source)
                    for segment in fixTrail(_coconut_case_x_1)  #76 (line in Coconut source)
                    for piece in _pieces(_coconut_case_eps_0, _coconut_case_d_1.func, 100, segment)])  #77 (line in Coconut source)
            return line._replace(unLoc=glueTrail(line.unLoc)) if isLoop(_coconut_case_trail_1) else line  #80 (line in Coconut source)
        _coconut_case_eps_1 = _coconut_case_d_2 = _coconut_case_x_2 = _coconut_sentinel  #81 (line in Coconut source)
        return Path(tuple((_deformed(_coconut_case_eps_1, _coconut_case_d_2, trail) for trail in toPath(_coconut_case_x_2).trails)))  #81 (line in Coconut source)


else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('0 eps, d, x', {"eps": '_coconut.typing.Optional[float]', "d": 'Deformation', "x": 'T.Any', "return": 'T.Any'})  #67 (line in Coconut source)
    def _deformed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #67 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #67 (line in Coconut source)
        while True:  #67 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #69 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #69 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, Deformation)) and (_coconut.isinstance(_coconut_match_temp_1, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point))):  #69 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Deformation and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Deformation, 'Deformation', 1)  #69 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1  #69 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #69 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_2[0]  #69 (line in Coconut source)
                            if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    func = _coconut_match_set_name_func  #69 (line in Coconut source)
                    p = _coconut_match_set_name_p  #69 (line in Coconut source)

                    return _coconut_tail_call_of(func)(p)  #69 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #70 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #70 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Located if TYPE_CHECKING or _coconut_type(Located) is _coconut_type else _coconut_checkable(Located)):  #70 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_3  #70 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4  #70 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Located, 'Located', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #70 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_5[0]  #70 (line in Coconut source)
                                _coconut_match_set_name_trail = _coconut_match_temp_5[1]  #70 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_temp_5[1]  #70 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_6, Trail if TYPE_CHECKING or _coconut_type(Trail) is _coconut_type else _coconut_checkable(Trail)):  #70 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                        _coconut_match_check_0 = True  #70 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #70 (line in Coconut source)
                                _coconut_match_check_0 = None  #70 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_4, Located, 'Located', 2, ())  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    d = _coconut_match_set_name_d  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)
                    start = _coconut_match_set_name_start  #70 (line in Coconut source)
                    trail = _coconut_match_set_name_trail  #70 (line in Coconut source)

                    try:  #71 (line in Coconut source)
                        _coconut_tre_check_0 = _deformed is _coconut_recursive_func_0  #71 (line in Coconut source)
                    except _coconut.NameError:  #71 (line in Coconut source)
                        _coconut_tre_check_0 = False  #71 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #71 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(0.01 * max((distance(p.unP, start.unP) for p in trailVertices(x))), d, x)  #71 (line in Coconut source)
                        continue  #71 (line in Coconut source)
                    else:  #71 (line in Coconut source)
                        return _coconut_tail_call_of(_deformed)(0.01 * max((distance(p.unP, start.unP) for p in trailVertices(x))), d, x)  #71 (line in Coconut source)


            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("eps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("eps")  #72 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #72 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Located if TYPE_CHECKING or _coconut_type(Located) is _coconut_type else _coconut_checkable(Located)):  #72 (line in Coconut source)
                        _coconut_match_set_name_eps = _coconut_match_temp_7  #72 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_8  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #72 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Located, 'Located', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_trail = _coconut_match_temp_10[1]  #72 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10[1]  #72 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_11, Trail if TYPE_CHECKING or _coconut_type(Trail) is _coconut_type else _coconut_checkable(Trail)):  #72 (line in Coconut source)
                                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                    _coconut_match_check_0 = True  #72 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #72 (line in Coconut source)
                            _coconut_match_check_0 = None  #72 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, Located, 'Located', 2, ())  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #72 (line in Coconut source)
                    d = _coconut_match_set_name_d  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)
                    trail = _coconut_match_set_name_trail  #72 (line in Coconut source)

                    line = unfixTrail([  #73 (line in Coconut source)
                            piece  #75 (line in Coconut source)
                            for segment in fixTrail(x)  #76 (line in Coconut source)
                            for piece in _pieces(eps, d.func, 100, segment)])  #77 (line in Coconut source)
                    if isLoop(trail):  #80 (line in Coconut source)
                        return _coconut_tail_call_of(line._replace)(unLoc=glueTrail(line.unLoc))  #80 (line in Coconut source)
                    return line  #80 (line in Coconut source)

            if not _coconut_match_check_0:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("eps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("eps")  #81 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #81 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                    _coconut_match_set_name_eps = _coconut_match_temp_12  #81 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_13  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #81 (line in Coconut source)
                    d = _coconut_match_set_name_d  #81 (line in Coconut source)
                    x = _coconut_match_set_name_x  #81 (line in Coconut source)

                    return _coconut_tail_call_of(Path)(tuple((_deformed(eps, d, trail) for trail in toPath(x).trails)))  #81 (line in Coconut source)



            if not _coconut_match_check_0:  #67 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _deformed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #67 (line in Coconut source)
            return None  #67 (line in Coconut source)

    _coconut_recursive_func_0 = _deformed  #67 (line in Coconut source)



def _pieces(  #84 (line in Coconut source)
    eps: float,  #85 (line in Coconut source)
    func: _coconut.typing.Callable[[Point], Point],  #86 (line in Coconut source)
    tries: int,  #87 (line in Coconut source)
    segment: FixedSegment  #88 (line in Coconut source)
    ) -> T.List[FixedSegment]:  #89 (line in Coconut source)
    changed = _changed(func, segment)  #90 (line in Coconut source)
    if not tries or all(  #91 (line in Coconut source)
        (distance(func(atParam(segment, t)).unP, atParam(changed, t).unP) < eps  #92 (line in Coconut source)
        for t in (0.25, 0.5, 0.75))):  #93 (line in Coconut source)
        return [changed,]  #95 (line in Coconut source)
    before, after = splitAtParam(segment, 0.5)  #96 (line in Coconut source)
    return _pieces(eps, func, tries - 1, before) + _pieces(eps, func, tries - 1, after)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #84 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def _changed(func: _coconut.typing.Callable[[Point], Point], segment: FixedSegment) -> FixedSegment:  #100 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #100 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(FLinear, 2)[0] or FLinear) or _coconut.isinstance(segment, _coconut.unhandled_data_type(FCubic, 4)[0] or FCubic):  #100 (line in Coconut source)
                pass  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #100 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        if _coconut.isinstance(segment, FLinear):  #102 (line in Coconut source)
            _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[0]  #102 (line in Coconut source)
            _coconut_case_q_0 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[1]  #102 (line in Coconut source)
            return FLinear(func(_coconut_case_p_1), func(_coconut_case_q_0))  #102 (line in Coconut source)
        if _coconut.isinstance(segment, FCubic):  #103 (line in Coconut source)
            _coconut_case_p_2 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[0]  #103 (line in Coconut source)
            c1 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[1]  #103 (line in Coconut source)
            c2 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[2]  #103 (line in Coconut source)
            _coconut_case_q_1 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[3]  #103 (line in Coconut source)
            return FCubic(func(_coconut_case_p_2), func(c1), func(c2), func(_coconut_case_q_1))  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('2 func, segment', {"func": '_coconut.typing.Callable[[Point], Point]', "segment": 'FixedSegment', "return": 'FixedSegment'})  #100 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        if not _coconut_match_check_1:  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear)):  #102 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_16[0]  #102 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_16[1]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #102 (line in Coconut source)
                        _coconut_match_check_1 = None  #102 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, FLinear, 'FLinear', 2, ())  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                func = _coconut_match_set_name_func  #102 (line in Coconut source)
                p = _coconut_match_set_name_p  #102 (line in Coconut source)
                q = _coconut_match_set_name_q  #102 (line in Coconut source)

                return _coconut_tail_call_of(FLinear)(func(p), func(q))  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, FCubic if TYPE_CHECKING or _coconut_type(FCubic) is _coconut_type else _coconut_checkable(FCubic)):  #103 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_18[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_c1 = _coconut_match_temp_18[1]  #103 (line in Coconut source)
                        _coconut_match_set_name_c2 = _coconut_match_temp_18[2]  #103 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_18[3]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #103 (line in Coconut source)
                        _coconut_match_check_1 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, FCubic, 'FCubic', 4, ())  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                func = _coconut_match_set_name_func  #103 (line in Coconut source)
                p = _coconut_match_set_name_p  #103 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #103 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #103 (line in Coconut source)
                q = _coconut_match_set_name_q  #103 (line in Coconut source)

                return _coconut_tail_call_of(FCubic)(func(p), func(c1), func(c2), func(q))  #103 (line in Coconut source)



        if not _coconut_match_check_1:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #100 (line in Coconut source)




__all__ = ["Deformation", "deform", "deform_", "asDeformation"]  #106 (line in Coconut source)
