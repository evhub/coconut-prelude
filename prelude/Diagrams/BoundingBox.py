#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23b0b884

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Diagrams/BoundingBox.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.BoundingBox (the diagrams-lib package): rectangles around things.

A box is a Monoid, whose <> is around both, and mempty is around nothing.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #11 (line in Coconut source)
from prelude.Data.Monoid import Any  #12 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import Envelope  #13 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import appEnvelope  #13 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import getEnvelope  #13 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import pointsEnvelope  #13 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginTo  #14 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #15 (line in Coconut source)
from prelude.Diagrams.Core.Query import Query  #16 (line in Coconut source)
from prelude.Diagrams.Core.Trace import Trace  #17 (line in Coconut source)
from prelude.Diagrams.Core.Trace import emptyTrace  #17 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #18 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #18 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #18 (line in Coconut source)
from prelude.Diagrams.Segment import FLinear  #19 (line in Coconut source)
from prelude.Linear.Affine import P  #20 (line in Coconut source)
from prelude.Linear.Affine import Point  #20 (line in Coconut source)
from prelude.Linear.V2 import V2  #21 (line in Coconut source)


class BoundingBox(_coconut.typing.NamedTuple("BoundingBox", [("corners", '_coconut.typing.Optional[((_coconut.typing.Tuple[Point, Point]))]')])):  #24 (line in Coconut source)
    """
    newtype BoundingBox v n
    -- from its lower left corner to its upper right one
    """  #28 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('corners',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        corners: _coconut.typing.Optional[((_coconut.typing.Tuple[Point, Point]))]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (corners,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    if TYPE_CHECKING:  #30 (line in Coconut source)
        def __mappend__(self, other: BoundingBox) -> BoundingBox:  #30 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #30 (line in Coconut source)
                if _coconut.isinstance(self, _coconut.unhandled_data_type(BoundingBox, 1)[0] or BoundingBox):  #30 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.fields_of(BoundingBox)(self)[0]  #30 (line in Coconut source)
                    if _coconut_exhaustiveness_field_0 is None:  #30 (line in Coconut source)
                        pass  #30 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #30 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #30 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = _coconut_exhaustiveness_field_0[0]  #30 (line in Coconut source)
                        _coconut_exhaustiveness_field_2 = _coconut_exhaustiveness_field_0[1]  #30 (line in Coconut source)
                        if _coconut.isinstance(other, _coconut.unhandled_data_type(BoundingBox, 1)[0] or BoundingBox):  #30 (line in Coconut source)
                            _coconut_exhaustiveness_field_3 = _coconut.fields_of(BoundingBox)(other)[0]  #30 (line in Coconut source)
                            if _coconut_exhaustiveness_field_3 is None:  #30 (line in Coconut source)
                                pass  #30 (line in Coconut source)
                            elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_3) == 2:  #30 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #30 (line in Coconut source)
                                _coconut_exhaustiveness_field_4 = _coconut_exhaustiveness_field_3[0]  #30 (line in Coconut source)
                                _coconut_exhaustiveness_field_5 = _coconut_exhaustiveness_field_3[1]  #30 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(P, 1)[0] or P):  #30 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(P, 1)[0] or P):  #30 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(P, 1)[0] or P):  #30 (line in Coconut source)
                                            if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(P, 1)[0] or P):  #30 (line in Coconut source)
                                                pass  #30 (line in Coconut source)
                                            else:  #30 (line in Coconut source)
                                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #30 (line in Coconut source)
                                        else:  #30 (line in Coconut source)
                                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #30 (line in Coconut source)
                                    else:  #30 (line in Coconut source)
                                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #30 (line in Coconut source)
                                else:  #30 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #30 (line in Coconut source)
                            else:  #30 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_3, _coconut_exhaustiveness_field_3 if not _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #30 (line in Coconut source)
                        else:  #30 (line in Coconut source)
                            _coconut.match_must_be_total(other)  #30 (line in Coconut source)
                    else:  #30 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #30 (line in Coconut source)
                        if _coconut.isinstance(other, _coconut.unhandled_data_type(BoundingBox, 1)[0] or BoundingBox):  #30 (line in Coconut source)
                            _coconut_exhaustiveness_field_6 = _coconut.fields_of(BoundingBox)(other)[0]  #30 (line in Coconut source)
                            if _coconut_exhaustiveness_field_6 is None:  #30 (line in Coconut source)
                                pass  #30 (line in Coconut source)
                            else:  #30 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #30 (line in Coconut source)
                        else:  #30 (line in Coconut source)
                            _coconut.match_must_be_total(other)  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut.match_unhandled(self)  #30 (line in Coconut source)
                    if _coconut.isinstance(other, _coconut.unhandled_data_type(BoundingBox, 1)[0] or BoundingBox):  #30 (line in Coconut source)
                        _coconut_exhaustiveness_field_7 = _coconut.fields_of(BoundingBox)(other)[0]  #30 (line in Coconut source)
                        if _coconut_exhaustiveness_field_7 is None:  #30 (line in Coconut source)
                            pass  #30 (line in Coconut source)
                        else:  #30 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #30 (line in Coconut source)
                    else:  #30 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #30 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
            if _coconut.isinstance(self, BoundingBox) and _coconut.bool():  #32 (line in Coconut source)
                _coconut_case_item_0 = _coconut.fields_of(BoundingBox)(self)[0]  #32 (line in Coconut source)
                assert _coconut_case_item_0 is None  #32 (line in Coconut source)
                return other  #32 (line in Coconut source)
            if _coconut.isinstance(other, BoundingBox) and _coconut.bool():  #33 (line in Coconut source)
                _coconut_case_item_1 = _coconut.fields_of(BoundingBox)(other)[0]  #33 (line in Coconut source)
                assert _coconut_case_item_1 is None  #33 (line in Coconut source)
                return self  #33 (line in Coconut source)
            if _coconut.isinstance(self, BoundingBox) and _coconut.isinstance(other, BoundingBox) and _coconut.bool():  #34 (line in Coconut source)
                _coconut_case_item_2 = _coconut.fields_of(BoundingBox)(self)[0]  #34 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #34 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) == 2  #34 (line in Coconut source)
                _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, P)  #34 (line in Coconut source)
                _coconut_case_item_4 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, P)  #34 (line in Coconut source)
                _coconut_case_item_5 = _coconut.fields_of(BoundingBox)(other)[0]  #34 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #34 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_5) == 2  #34 (line in Coconut source)
                _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, P)  #34 (line in Coconut source)
                _coconut_case_item_7 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_7, P)  #34 (line in Coconut source)
                l1 = _coconut.fields_of(P)(_coconut_case_item_3)[0]  #34 (line in Coconut source)
                u1 = _coconut.fields_of(P)(_coconut_case_item_4)[0]  #34 (line in Coconut source)
                l2 = _coconut.fields_of(P)(_coconut_case_item_6)[0]  #34 (line in Coconut source)
                u2 = _coconut.fields_of(P)(_coconut_case_item_7)[0]  #34 (line in Coconut source)
                return BoundingBox((  #34 (line in Coconut source)
                    P(V2(min(l1.x, l2.x), min(l1.y, l2.y))), P(V2(max(u1.x, u2.x), max(u1.y, u2.y)))))  #35 (line in Coconut source)

            raise _coconut.NotImplementedError  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'BoundingBox', "return": 'BoundingBox'}, classdict=_coconut.locals())  #30 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #30 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #30 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #30 (line in Coconut source)
            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #32 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #32 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, BoundingBox):  #32 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #32 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] is None):  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    other = _coconut_match_set_name_other  #32 (line in Coconut source)

                    return other  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #33 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, BoundingBox):  #33 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
                        if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[0] is None):  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    self = _coconut_match_set_name_self  #33 (line in Coconut source)

                    return self  #33 (line in Coconut source)

            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 2:  #34 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #34 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #34 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, BoundingBox)) and (_coconut.isinstance(_coconut_match_temp_6, BoundingBox)):  #34 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #34 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_7[0]  #34 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_8[0]  #34 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2) and ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #34 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_9[0]  #34 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_9[1]  #34 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_temp_10[0]  #34 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_temp_10[1]  #34 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_11, P)) and (_coconut.isinstance(_coconut_match_temp_12, P)) and (_coconut.isinstance(_coconut_match_temp_13, P)) and (_coconut.isinstance(_coconut_match_temp_14, P)):  #34 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_11, P, 'P', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_12, P, 'P', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_13, P, 'P', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_14, P, 'P', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None) and (_coconut_match_temp_18 is not None):  #34 (line in Coconut source)
                                        _coconut_match_set_name_l1 = _coconut_match_temp_15[0]  #34 (line in Coconut source)
                                        _coconut_match_set_name_u1 = _coconut_match_temp_16[0]  #34 (line in Coconut source)
                                        _coconut_match_set_name_l2 = _coconut_match_temp_17[0]  #34 (line in Coconut source)
                                        _coconut_match_set_name_u2 = _coconut_match_temp_18[0]  #34 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                            _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    l1 = _coconut_match_set_name_l1  #34 (line in Coconut source)
                    u1 = _coconut_match_set_name_u1  #34 (line in Coconut source)
                    l2 = _coconut_match_set_name_l2  #34 (line in Coconut source)
                    u2 = _coconut_match_set_name_u2  #34 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #34 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def __mappend__:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #34 (line in Coconut source)

                    return BoundingBox((  #34 (line in Coconut source)
                        P(V2(min(l1.x, l2.x), min(l1.y, l2.y))), P(V2(max(u1.x, u2.x), max(u1.y, u2.y)))))  #35 (line in Coconut source)


            if _coconut_match_check_0 is False:  #30 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




    @staticmethod  #38 (line in Coconut source)
    def __mempty__() -> BoundingBox:  #39 (line in Coconut source)
        return emptyBox  #39 (line in Coconut source)


    def __moveOriginTo__(self, o: Point) -> BoundingBox:  #41 (line in Coconut source)
        return BoundingBox(moveOriginTo(o, self.corners)) if self.corners is not None else self  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __getEnvelope__(self) -> Envelope:  #44 (line in Coconut source)
        return _coconut_tail_call_of(pointsEnvelope)(getAllCorners(self))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __getTrace__(self) -> Trace:  #46 (line in Coconut source)
        if self.corners is None:  #47 (line in Coconut source)
            return emptyTrace  #48 (line in Coconut source)
        a, b, c, d = getAllCorners(self)  #49 (line in Coconut source)
        return _coconut_tail_call_of(Trace)(tuple(  #50 (line in Coconut source)
            (hits for p, q in ((a, b), (b, d), (d, c), (c, a)) for hits in FLinear(p, q).__getTrace__().hits)))  #51 (line in Coconut source)


    def __repr__(self) -> str:  #54 (line in Coconut source)
        return "emptyBox" if self.corners is None else f"fromCorners({self.corners[0]!r}, {self.corners[1]!r})"  #55 (line in Coconut source)


#: emptyBox :: BoundingBox v n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('corners',))  #55 (line in Coconut source)

emptyBox = BoundingBox(None)  #59 (line in Coconut source)


def fromCorners(lower: Point, upper: Point) -> BoundingBox:  #62 (line in Coconut source)
    """
    fromCorners :: Point v n -> Point v n -> BoundingBox v n
    -- which is empty unless they are the lower left one and the upper right one
    """  #66 (line in Coconut source)
    return BoundingBox((lower, upper)) if lower.unP.x <= upper.unP.x and lower.unP.y <= upper.unP.y else emptyBox  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCorners)  #62 (line in Coconut source)


def fromPoint(p: Point) -> BoundingBox:  #70 (line in Coconut source)
    """
    fromPoint :: Point v n -> BoundingBox v n
    """  #73 (line in Coconut source)
    return BoundingBox((p, p))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPoint)  #70 (line in Coconut source)


def fromPoints(ps: _coconut.typing.Iterable[Point]) -> BoundingBox:  #77 (line in Coconut source)
    """
    fromPoints :: [Point v n] -> BoundingBox v n
    """  #80 (line in Coconut source)
    return reduce(lambda x, y: x.__mappend__(y), map(fromPoint, ps), emptyBox)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPoints)  #77 (line in Coconut source)


def boundingBox(x: T.Any) -> BoundingBox:  #84 (line in Coconut source)
    """
    boundingBox :: Enveloped a => a -> BoundingBox v n
    -- of anything that has an envelope
    """  #88 (line in Coconut source)
    _coconut_case_match_to_0 = appEnvelope(getEnvelope(x))  #89 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
    if TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #90 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #90 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #90 (line in Coconut source)
            _coconut_case_match_check_0 = True  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
        return emptyBox  #91 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #92 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #92 (line in Coconut source)
            func = _coconut_sentinel  #92 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #92 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #92 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_20[0]  #92 (line in Coconut source)
                _coconut_case_match_check_0 = True  #92 (line in Coconut source)
        if _coconut_case_match_check_0:  #92 (line in Coconut source)
            func = _coconut_match_set_name_func  #92 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
            return BoundingBox((  #93 (line in Coconut source)
                P(V2(-func(V2(-1, 0)), -func(V2(0, -1)))), P(V2(func(V2(1, 0)), func(V2(0, 1))))))  #94 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #89 (line in Coconut source)
                _coconut.match_already_handled()  #89 (line in Coconut source)
            else:  #89 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #89 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundingBox)  #84 (line in Coconut source)


def isEmptyBox(box: BoundingBox) -> bool:  #98 (line in Coconut source)
    """
    isEmptyBox :: BoundingBox v n -> Bool
    """  #101 (line in Coconut source)
    return box.corners is None  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyBox)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def getCorners(box: BoundingBox) -> Maybe[(_coconut.typing.Tuple[Point, Point])]:  #105 (line in Coconut source)
    """
    getCorners :: BoundingBox v n -> Maybe (Point v n, Point v n)
    """  #108 (line in Coconut source)
    if box.corners is None:  #109 (line in Coconut source)
        return nothing  #109 (line in Coconut source)
    return _coconut_tail_call_of(Just)(box.corners)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCorners)  #105 (line in Coconut source)


def getAllCorners(box: BoundingBox) -> T.List[Point]:  #112 (line in Coconut source)
    """
    getAllCorners :: BoundingBox v n -> [Point v n]
    """  #115 (line in Coconut source)
    if box.corners is None:  #116 (line in Coconut source)
        return []  #117 (line in Coconut source)
    (x0, y0), (x1, y1) = box.corners[0].unP, box.corners[1].unP  #118 (line in Coconut source)
    return [P(V2(x, y)) for x in (x0, x1) for y in (y0, y1)]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllCorners)  #112 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def boxExtents(box: BoundingBox) -> Vector:  #122 (line in Coconut source)
    """
    boxExtents :: BoundingBox v n -> v n
    -- how wide and high it is
    """  #126 (line in Coconut source)
    if box.corners is None:  #127 (line in Coconut source)
        return _coconut_tail_call_of(V2)(0, 0)  #127 (line in Coconut source)
    return box.corners[1].unP - box.corners[0].unP  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxExtents)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def boxCenter(box: BoundingBox) -> Maybe[Point]:  #130 (line in Coconut source)
    """
    boxCenter :: BoundingBox v n -> Maybe (Point v n)
    """  #133 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(P((l.unP + u.unP) * 0.5)) for [l, u] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #134 (line in Coconut source)
    else:  #134 (line in Coconut source)
        @_coconut_tco  #134 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #134 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
            _coconut_match_check_1 = False  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #134 (line in Coconut source)
                l = _coconut_sentinel  #134 (line in Coconut source)
                u = _coconut_sentinel  #134 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #134 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #134 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_21[0]  #134 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_21[1]  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                l = _coconut_match_set_name_l  #134 (line in Coconut source)
                u = _coconut_match_set_name_u  #134 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #134 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'getCorners(box) |> \\fmap$(def ((l, u)) => P((l.unP + u.unP) * 0.5))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)
            if _coconut_match_check_1 is False:  #134 (line in Coconut source)
                raise _coconut_FunctionMatchError('getCorners(box) |> \\fmap$(def ((l, u)) => P((l.unP + u.unP) * 0.5))', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
            return _coconut_tail_call_of(P)((l.unP + u.unP) * 0.5)  #134 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(P((l.unP + u.unP) * 0.5)) for [l, u] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), getCorners(box))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxCenter)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def mCenterPoint(x: T.Any) -> Maybe[Point]:  #137 (line in Coconut source)
    """
    mCenterPoint :: Enveloped a => a -> Maybe (Point v n)
    -- the middle of something's box
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(boxCenter)(boundingBox(x))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mCenterPoint)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def centerPoint(x: T.Any) -> Point:  #145 (line in Coconut source)
    """
    centerPoint :: Enveloped a => a -> Point v n
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(origin, mCenterPoint(x))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerPoint)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def boxTransform(u: BoundingBox, v: BoundingBox) -> Maybe[Transformation]:  #152 (line in Coconut source)
    """
    boxTransform :: BoundingBox v n -> BoundingBox v n -> Maybe (Transformation v n)
    -- what takes the first one to the second one
    """  #156 (line in Coconut source)
    if u.corners is None or v.corners is None:  #157 (line in Coconut source)
        return nothing  #158 (line in Coconut source)
    from_size, to_size = boxExtents(u), boxExtents(v)  #159 (line in Coconut source)
    sx, sy = to_size.x / from_size.x, to_size.y / from_size.y  #160 (line in Coconut source)
    from_corner, to_corner = u.corners[0].unP, v.corners[0].unP  #161 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Transformation(sx, 0, 0, sy, to_corner.x - sx * from_corner.x, to_corner.y - sy * from_corner.y))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxTransform)  #152 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def boxFit(box: BoundingBox, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #165 (line in Coconut source)
    """
    boxFit :: (Enveloped a, Transformable a, Monoid a) => BoundingBox v n -> a -> a
    -- makes something just as large as the box, and puts it there
    """  #169 (line in Coconut source)
    _coconut_case_match_to_1 = boxTransform(boundingBox(x), box)  #170 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #171 (line in Coconut source)
        _coconut_match_set_name_t = _coconut_sentinel  #171 (line in Coconut source)
        t = _coconut_sentinel  #171 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #171 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #171 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_match_temp_22[0]  #171 (line in Coconut source)
            _coconut_case_match_check_1 = True  #171 (line in Coconut source)
    if _coconut_case_match_check_1:  #171 (line in Coconut source)
        t = _coconut_match_set_name_t  #171 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #171 (line in Coconut source)
        return _coconut_tail_call_of(transform)(t, x)  #172 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #173 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #173 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #173 (line in Coconut source)
                _coconut_case_match_check_1 = True  #173 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #173 (line in Coconut source)
            return _coconut_tail_call_of(T.cast(T.Any, x).__mempty__)()  #174 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #170 (line in Coconut source)
                _coconut.match_already_handled()  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #170 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxFit)  #165 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _each(func: _coconut.typing.Callable[[float, float], bool], p: Point, q: Point) -> bool:  #177 (line in Coconut source)
    if TYPE_CHECKING:  #178 (line in Coconut source)
        return func(p.unP.x, q.unP.x) and func(p.unP.y, q.unP.y)  #178 (line in Coconut source)
    else:  #178 (line in Coconut source)
        _coconut_tail_operand_0 = func(p.unP.x, q.unP.x)  #178 (line in Coconut source)
        if not _coconut_tail_operand_0:  #178 (line in Coconut source)
            return _coconut_tail_operand_0  #178 (line in Coconut source)
        return _coconut_tail_call_of(func)(p.unP.y, q.unP.y)  #178 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #177 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def contains(box: BoundingBox, p: Point) -> bool:  #181 (line in Coconut source)
        """
    contains :: BoundingBox v n -> Point v n -> Bool
    """  #181 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #181 (line in Coconut source)
            if _coconut.isinstance(box, BoundingBox):  #181 (line in Coconut source)
                _coconut_exhaustiveness_field_8 = box[0]  #181 (line in Coconut source)
                if _coconut_exhaustiveness_field_8 is None or _coconut.isinstance(_coconut_exhaustiveness_field_8, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_8) == 2:  #181 (line in Coconut source)
                    pass  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_8, _coconut_exhaustiveness_field_8 if not _coconut.isinstance(_coconut_exhaustiveness_field_8, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #181 (line in Coconut source)
            else:  #181 (line in Coconut source)
                _coconut.match_must_be_total(box)  #181 (line in Coconut source)
        if _coconut.isinstance(box, BoundingBox) and box.corners is None and _coconut.bool():  #186 (line in Coconut source)
            return False  #186 (line in Coconut source)
        if _coconut.isinstance(box, BoundingBox) and _coconut.isinstance(box.corners, _coconut.abc.Sequence) and not _coconut.isinstance(box.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(box.corners) == 2 and _coconut.bool():  #187 (line in Coconut source)
            l = box.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #187 (line in Coconut source)
            u = box.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #187 (line in Coconut source)
            return _each((_coconut.operator.le), l, p) and _each((_coconut.operator.le), p, u)  #187 (line in Coconut source)


        raise _coconut.NotImplementedError  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('1 box, p', {"box": 'BoundingBox', "p": 'Point', "return": 'bool'})  #184 (line in Coconut source)
    def contains(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
        """
    contains :: BoundingBox v n -> Point v n -> Bool
    """  #181 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        if not _coconut_match_check_2:  #186 (line in Coconut source)
            if _coconut_match_args_len == 2:  #186 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, BoundingBox):  #186 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is BoundingBox and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, BoundingBox, 'BoundingBox', 1)  #186 (line in Coconut source)
                    if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_25[0] is None):  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)

                return False  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, BoundingBox):  #187 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is BoundingBox and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, BoundingBox, 'BoundingBox', 1)  #187 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_27  #187 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #187 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[0]  #187 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #187 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_29[0]  #187 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_29[1]  #187 (line in Coconut source)
                            if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                l = _coconut_match_set_name_l  #187 (line in Coconut source)
                u = _coconut_match_set_name_u  #187 (line in Coconut source)
                p = _coconut_match_set_name_p  #187 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #187 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def contains:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #187 (line in Coconut source)

                if TYPE_CHECKING:  #187 (line in Coconut source)
                    return _each((_coconut.operator.le), l, p) and _each((_coconut.operator.le), p, u)  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_tail_operand_1 = _each((_coconut.operator.le), l, p)  #187 (line in Coconut source)
                    if not _coconut_tail_operand_1:  #187 (line in Coconut source)
                        return _coconut_tail_operand_1  #187 (line in Coconut source)
                    return _coconut_tail_call_of(_each)((_coconut.operator.le), p, u)  #187 (line in Coconut source)




        if _coconut_match_check_2 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def contains:', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def contains_(box: BoundingBox, p: Point) -> bool:  #190 (line in Coconut source)
        """
    contains' :: BoundingBox v n -> Point v n -> Bool
    -- which doesn't count its edges
    """  #190 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #190 (line in Coconut source)
            if _coconut.isinstance(box, BoundingBox):  #190 (line in Coconut source)
                _coconut_exhaustiveness_field_9 = box[0]  #190 (line in Coconut source)
                if _coconut_exhaustiveness_field_9 is None or _coconut.isinstance(_coconut_exhaustiveness_field_9, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_9) == 2:  #190 (line in Coconut source)
                    pass  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_9, _coconut_exhaustiveness_field_9 if not _coconut.isinstance(_coconut_exhaustiveness_field_9, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #190 (line in Coconut source)
            else:  #190 (line in Coconut source)
                _coconut.match_must_be_total(box)  #190 (line in Coconut source)
        if _coconut.isinstance(box, BoundingBox) and box.corners is None and _coconut.bool():  #196 (line in Coconut source)
            return False  #196 (line in Coconut source)
        if _coconut.isinstance(box, BoundingBox) and _coconut.isinstance(box.corners, _coconut.abc.Sequence) and not _coconut.isinstance(box.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(box.corners) == 2 and _coconut.bool():  #197 (line in Coconut source)
            l = box.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            u = box.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            return _each((_coconut.operator.lt), l, p) and _each((_coconut.operator.lt), p, u)  #197 (line in Coconut source)


        raise _coconut.NotImplementedError  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('1 box, p', {"box": 'BoundingBox', "p": 'Point', "return": 'bool'})  #194 (line in Coconut source)
    def contains_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)
        """
    contains' :: BoundingBox v n -> Point v n -> Bool
    -- which doesn't count its edges
    """  #190 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        if not _coconut_match_check_3:  #196 (line in Coconut source)
            if _coconut_match_args_len == 2:  #196 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, BoundingBox):  #196 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is BoundingBox and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, BoundingBox, 'BoundingBox', 1)  #196 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_31[0] is None):  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_3 = True  #196 (line in Coconut source)
            if _coconut_match_check_3:  #196 (line in Coconut source)

                return False  #196 (line in Coconut source)

        if not _coconut_match_check_3:  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #197 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, BoundingBox):  #197 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is BoundingBox and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, BoundingBox, 'BoundingBox', 1)  #197 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_33  #197 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #197 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #197 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #197 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_35[0]  #197 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_35[1]  #197 (line in Coconut source)
                            if not _coconut_match_kwargs:  #197 (line in Coconut source)
                                _coconut_match_check_3 = True  #197 (line in Coconut source)
            if _coconut_match_check_3:  #197 (line in Coconut source)
                l = _coconut_match_set_name_l  #197 (line in Coconut source)
                u = _coconut_match_set_name_u  #197 (line in Coconut source)
                p = _coconut_match_set_name_p  #197 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #197 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def contains_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)

                if TYPE_CHECKING:  #197 (line in Coconut source)
                    return _each((_coconut.operator.lt), l, p) and _each((_coconut.operator.lt), p, u)  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_tail_operand_2 = _each((_coconut.operator.lt), l, p)  #197 (line in Coconut source)
                    if not _coconut_tail_operand_2:  #197 (line in Coconut source)
                        return _coconut_tail_operand_2  #197 (line in Coconut source)
                    return _coconut_tail_call_of(_each)((_coconut.operator.lt), p, u)  #197 (line in Coconut source)




        if _coconut_match_check_3 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def contains_:', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def inside(x: BoundingBox, y: BoundingBox) -> bool:  #200 (line in Coconut source)
        """
    inside :: BoundingBox v n -> BoundingBox v n -> Bool
    -- if the first one is inside of the second one
    """  #200 (line in Coconut source)

        if _coconut.isinstance(x, BoundingBox) and _coconut.isinstance(x.corners, _coconut.abc.Sequence) and not _coconut.isinstance(x.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(x.corners) == 2 and _coconut.isinstance(y, BoundingBox) and _coconut.isinstance(y.corners, _coconut.abc.Sequence) and not _coconut.isinstance(y.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(y.corners) == 2 and _coconut.bool():  #206 (line in Coconut source)
            l1 = x.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
            u1 = x.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
            l2 = y.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
            u2 = y.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
            return _each((_coconut.operator.le), l2, l1) and _each((_coconut.operator.le), u1, u2)  #206 (line in Coconut source)
        return False  #207 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'BoundingBox', "y": 'BoundingBox', "return": 'bool'})  #204 (line in Coconut source)
    def inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """
    inside :: BoundingBox v n -> BoundingBox v n -> Bool
    -- if the first one is inside of the second one
    """  #200 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not _coconut_match_check_4:  #206 (line in Coconut source)
            if _coconut_match_args_len == 2:  #206 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #206 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #206 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_36, BoundingBox)) and (_coconut.isinstance(_coconut_match_temp_37, BoundingBox)):  #206 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is BoundingBox and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, BoundingBox, 'BoundingBox', 1)  #206 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is BoundingBox and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, BoundingBox, 'BoundingBox', 1)  #206 (line in Coconut source)
                    if (_coconut_match_temp_38 is not None) and (_coconut_match_temp_39 is not None):  #206 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38[0]  #206 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39[0]  #206 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2) and ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2):  #206 (line in Coconut source)
                            _coconut_match_set_name_l1 = _coconut_match_temp_40[0]  #206 (line in Coconut source)
                            _coconut_match_set_name_u1 = _coconut_match_temp_40[1]  #206 (line in Coconut source)
                            _coconut_match_set_name_l2 = _coconut_match_temp_41[0]  #206 (line in Coconut source)
                            _coconut_match_set_name_u2 = _coconut_match_temp_41[1]  #206 (line in Coconut source)
                            if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                _coconut_match_check_4 = True  #206 (line in Coconut source)
            if _coconut_match_check_4:  #206 (line in Coconut source)
                l1 = _coconut_match_set_name_l1  #206 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #206 (line in Coconut source)
                l2 = _coconut_match_set_name_l2  #206 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #206 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #206 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)

                if TYPE_CHECKING:  #206 (line in Coconut source)
                    return _each((_coconut.operator.le), l2, l1) and _each((_coconut.operator.le), u1, u2)  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_tail_operand_3 = _each((_coconut.operator.le), l2, l1)  #206 (line in Coconut source)
                    if not _coconut_tail_operand_3:  #206 (line in Coconut source)
                        return _coconut_tail_operand_3  #206 (line in Coconut source)
                    return _coconut_tail_call_of(_each)((_coconut.operator.le), u1, u2)  #206 (line in Coconut source)


        if not _coconut_match_check_4:  #207 (line in Coconut source)
            if _coconut_match_args_len == 2:  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_4 = True  #207 (line in Coconut source)
            if _coconut_match_check_4:  #207 (line in Coconut source)

                return False  #207 (line in Coconut source)



        if _coconut_match_check_4 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def inside:', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def inside_(x: BoundingBox, y: BoundingBox) -> bool:  #210 (line in Coconut source)
        """
    inside' :: BoundingBox v n -> BoundingBox v n -> Bool
    -- without touching its edges
    """  #210 (line in Coconut source)

        if _coconut.isinstance(x, BoundingBox) and _coconut.isinstance(x.corners, _coconut.abc.Sequence) and not _coconut.isinstance(x.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(x.corners) == 2 and _coconut.isinstance(y, BoundingBox) and _coconut.isinstance(y.corners, _coconut.abc.Sequence) and not _coconut.isinstance(y.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(y.corners) == 2 and _coconut.bool():  #216 (line in Coconut source)
            l1 = x.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            u1 = x.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            l2 = y.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            u2 = y.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            return _each((_coconut.operator.lt), l2, l1) and _each((_coconut.operator.lt), u1, u2)  #216 (line in Coconut source)
        return False  #217 (line in Coconut source)


else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'BoundingBox', "y": 'BoundingBox', "return": 'bool'})  #214 (line in Coconut source)
    def inside_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    inside' :: BoundingBox v n -> BoundingBox v n -> Bool
    -- without touching its edges
    """  #210 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        if not _coconut_match_check_5:  #216 (line in Coconut source)
            if _coconut_match_args_len == 2:  #216 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #216 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_42, BoundingBox)) and (_coconut.isinstance(_coconut_match_temp_43, BoundingBox)):  #216 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is BoundingBox and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, BoundingBox, 'BoundingBox', 1)  #216 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is BoundingBox and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, BoundingBox, 'BoundingBox', 1)  #216 (line in Coconut source)
                    if (_coconut_match_temp_44 is not None) and (_coconut_match_temp_45 is not None):  #216 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_44[0]  #216 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_45[0]  #216 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2) and ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 2):  #216 (line in Coconut source)
                            _coconut_match_set_name_l1 = _coconut_match_temp_46[0]  #216 (line in Coconut source)
                            _coconut_match_set_name_u1 = _coconut_match_temp_46[1]  #216 (line in Coconut source)
                            _coconut_match_set_name_l2 = _coconut_match_temp_47[0]  #216 (line in Coconut source)
                            _coconut_match_set_name_u2 = _coconut_match_temp_47[1]  #216 (line in Coconut source)
                            if not _coconut_match_kwargs:  #216 (line in Coconut source)
                                _coconut_match_check_5 = True  #216 (line in Coconut source)
            if _coconut_match_check_5:  #216 (line in Coconut source)
                l1 = _coconut_match_set_name_l1  #216 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #216 (line in Coconut source)
                l2 = _coconut_match_set_name_l2  #216 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #216 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #216 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def inside_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                if TYPE_CHECKING:  #216 (line in Coconut source)
                    return _each((_coconut.operator.lt), l2, l1) and _each((_coconut.operator.lt), u1, u2)  #216 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_tail_operand_4 = _each((_coconut.operator.lt), l2, l1)  #216 (line in Coconut source)
                    if not _coconut_tail_operand_4:  #216 (line in Coconut source)
                        return _coconut_tail_operand_4  #216 (line in Coconut source)
                    return _coconut_tail_call_of(_each)((_coconut.operator.lt), u1, u2)  #216 (line in Coconut source)


        if not _coconut_match_check_5:  #217 (line in Coconut source)
            if _coconut_match_args_len == 2:  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_5 = True  #217 (line in Coconut source)
            if _coconut_match_check_5:  #217 (line in Coconut source)

                return False  #217 (line in Coconut source)



        if _coconut_match_check_5 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def inside_:', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




if TYPE_CHECKING:  #220 (line in Coconut source)
    def outside(x: BoundingBox, y: BoundingBox) -> bool:  #220 (line in Coconut source)
        """
    outside :: BoundingBox v n -> BoundingBox v n -> Bool
    -- if they have nothing in common, except perhaps their edges
    """  #220 (line in Coconut source)

        if _coconut.isinstance(x, BoundingBox) and _coconut.isinstance(x.corners, _coconut.abc.Sequence) and not _coconut.isinstance(x.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(x.corners) == 2 and _coconut.isinstance(y, BoundingBox) and _coconut.isinstance(y.corners, _coconut.abc.Sequence) and not _coconut.isinstance(y.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(y.corners) == 2 and _coconut.bool():  #226 (line in Coconut source)
            l1 = x.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #226 (line in Coconut source)
            u1 = x.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #226 (line in Coconut source)
            l2 = y.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #226 (line in Coconut source)
            u2 = y.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #226 (line in Coconut source)
            return not (_each((_coconut.operator.gt), u1, l2) and _each((_coconut.operator.lt), l1, u2))  #226 (line in Coconut source)
        return True  #227 (line in Coconut source)


else:  #220 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'BoundingBox', "y": 'BoundingBox', "return": 'bool'})  #220 (line in Coconut source)
    def outside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
        """
    outside :: BoundingBox v n -> BoundingBox v n -> Bool
    -- if they have nothing in common, except perhaps their edges
    """  #220 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not _coconut_match_check_6:  #226 (line in Coconut source)
            if _coconut_match_args_len == 2:  #226 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #226 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_48, BoundingBox)) and (_coconut.isinstance(_coconut_match_temp_49, BoundingBox)):  #226 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is BoundingBox and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, BoundingBox, 'BoundingBox', 1)  #226 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is BoundingBox and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, BoundingBox, 'BoundingBox', 1)  #226 (line in Coconut source)
                    if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_51 is not None):  #226 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_50[0]  #226 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_51[0]  #226 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2) and ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_53) == 2):  #226 (line in Coconut source)
                            _coconut_match_set_name_l1 = _coconut_match_temp_52[0]  #226 (line in Coconut source)
                            _coconut_match_set_name_u1 = _coconut_match_temp_52[1]  #226 (line in Coconut source)
                            _coconut_match_set_name_l2 = _coconut_match_temp_53[0]  #226 (line in Coconut source)
                            _coconut_match_set_name_u2 = _coconut_match_temp_53[1]  #226 (line in Coconut source)
                            if not _coconut_match_kwargs:  #226 (line in Coconut source)
                                _coconut_match_check_6 = True  #226 (line in Coconut source)
            if _coconut_match_check_6:  #226 (line in Coconut source)
                l1 = _coconut_match_set_name_l1  #226 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #226 (line in Coconut source)
                l2 = _coconut_match_set_name_l2  #226 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #226 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #226 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def outside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)

                return not (_each((_coconut.operator.gt), u1, l2) and _each((_coconut.operator.lt), l1, u2))  #226 (line in Coconut source)

        if not _coconut_match_check_6:  #227 (line in Coconut source)
            if _coconut_match_args_len == 2:  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_6 = True  #227 (line in Coconut source)
            if _coconut_match_check_6:  #227 (line in Coconut source)

                return True  #227 (line in Coconut source)



        if _coconut_match_check_6 is False:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def outside:', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)




if TYPE_CHECKING:  #230 (line in Coconut source)
    def outside_(x: BoundingBox, y: BoundingBox) -> bool:  #230 (line in Coconut source)
        """
    outside' :: BoundingBox v n -> BoundingBox v n -> Bool
    -- without touching, either
    """  #230 (line in Coconut source)

        if _coconut.isinstance(x, BoundingBox) and _coconut.isinstance(x.corners, _coconut.abc.Sequence) and not _coconut.isinstance(x.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(x.corners) == 2 and _coconut.isinstance(y, BoundingBox) and _coconut.isinstance(y.corners, _coconut.abc.Sequence) and not _coconut.isinstance(y.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(y.corners) == 2 and _coconut.bool():  #236 (line in Coconut source)
            l1 = x.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #236 (line in Coconut source)
            u1 = x.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #236 (line in Coconut source)
            l2 = y.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #236 (line in Coconut source)
            u2 = y.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #236 (line in Coconut source)
            return not (_each((_coconut.operator.ge), u1, l2) and _each((_coconut.operator.le), l1, u2))  #236 (line in Coconut source)
        return True  #237 (line in Coconut source)


else:  #230 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'BoundingBox', "y": 'BoundingBox', "return": 'bool'})  #230 (line in Coconut source)
    def outside_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
        """
    outside' :: BoundingBox v n -> BoundingBox v n -> Bool
    -- without touching, either
    """  #230 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        if not _coconut_match_check_7:  #236 (line in Coconut source)
            if _coconut_match_args_len == 2:  #236 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #236 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_54, BoundingBox)) and (_coconut.isinstance(_coconut_match_temp_55, BoundingBox)):  #236 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is BoundingBox and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, BoundingBox, 'BoundingBox', 1)  #236 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is BoundingBox and _coconut.len(_coconut_match_temp_55) == 1 else _coconut_match_data_fields(_coconut_match_temp_55, BoundingBox, 'BoundingBox', 1)  #236 (line in Coconut source)
                    if (_coconut_match_temp_56 is not None) and (_coconut_match_temp_57 is not None):  #236 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_56[0]  #236 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_temp_57[0]  #236 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2) and ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2):  #236 (line in Coconut source)
                            _coconut_match_set_name_l1 = _coconut_match_temp_58[0]  #236 (line in Coconut source)
                            _coconut_match_set_name_u1 = _coconut_match_temp_58[1]  #236 (line in Coconut source)
                            _coconut_match_set_name_l2 = _coconut_match_temp_59[0]  #236 (line in Coconut source)
                            _coconut_match_set_name_u2 = _coconut_match_temp_59[1]  #236 (line in Coconut source)
                            if not _coconut_match_kwargs:  #236 (line in Coconut source)
                                _coconut_match_check_7 = True  #236 (line in Coconut source)
            if _coconut_match_check_7:  #236 (line in Coconut source)
                l1 = _coconut_match_set_name_l1  #236 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #236 (line in Coconut source)
                l2 = _coconut_match_set_name_l2  #236 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #236 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #236 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def outside_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)

                return not (_each((_coconut.operator.ge), u1, l2) and _each((_coconut.operator.le), l1, u2))  #236 (line in Coconut source)

        if not _coconut_match_check_7:  #237 (line in Coconut source)
            if _coconut_match_args_len == 2:  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_7 = True  #237 (line in Coconut source)
            if _coconut_match_check_7:  #237 (line in Coconut source)

                return True  #237 (line in Coconut source)



        if _coconut_match_check_7 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def outside_:', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)




if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def intersection(x: BoundingBox, y: BoundingBox) -> BoundingBox:  #240 (line in Coconut source)
        """
    intersection :: BoundingBox v n -> BoundingBox v n -> BoundingBox v n
    """  #240 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        if _coconut.isinstance(x,  #246 (line in Coconut source)
            BoundingBox) and _coconut.isinstance(x.corners, _coconut.abc.Sequence) and not _coconut.isinstance(x.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(x.corners) == 2 and _coconut.isinstance(y,  #245 (line in Coconut source)
            BoundingBox) and _coconut.isinstance(y.corners, _coconut.abc.Sequence) and not _coconut.isinstance(y.corners, (_coconut.str, _coconut.bytes)) and _coconut.len(y.corners) == 2 and _coconut.bool():  #245 (line in Coconut source)
            _coconut_case_item_8 = x.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #245 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, P)  #245 (line in Coconut source)
            _coconut_case_item_9 = x.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #245 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, P)  #245 (line in Coconut source)
            _coconut_case_item_10 = y.corners[0]  # pyright: ignore[reportGeneralTypeIssues]  #245 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, P)  #245 (line in Coconut source)
            _coconut_case_item_11 = y.corners[1]  # pyright: ignore[reportGeneralTypeIssues]  #245 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, P)  #245 (line in Coconut source)
            l1 = _coconut.fields_of(P)(_coconut_case_item_8)[0]  #245 (line in Coconut source)
            u1 = _coconut.fields_of(P)(_coconut_case_item_9)[0]  #245 (line in Coconut source)
            l2 = _coconut.fields_of(P)(_coconut_case_item_10)[0]  #245 (line in Coconut source)
            u2 = _coconut.fields_of(P)(_coconut_case_item_11)[0]  #245 (line in Coconut source)
            return fromCorners(  #245 (line in Coconut source)
                P(V2(max(l1.x, l2.x), max(l1.y, l2.y))), P(V2(min(u1.x, u2.x), min(u1.y, u2.y))))  #246 (line in Coconut source)
        return emptyBox  #248 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'BoundingBox', "y": 'BoundingBox', "return": 'BoundingBox'})  #243 (line in Coconut source)
    def intersection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
        """
    intersection :: BoundingBox v n -> BoundingBox v n -> BoundingBox v n
    """  #240 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        if not _coconut_match_check_8:  #245 (line in Coconut source)
            if _coconut_match_args_len == 2:  #245 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #245 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_60, BoundingBox)) and (_coconut.isinstance(_coconut_match_temp_61, BoundingBox)):  #245 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is BoundingBox and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, BoundingBox, 'BoundingBox', 1)  #245 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is BoundingBox and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, BoundingBox, 'BoundingBox', 1)  #245 (line in Coconut source)
                    if (_coconut_match_temp_62 is not None) and (_coconut_match_temp_63 is not None):  #245 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_62[0]  #245 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_63[0]  #245 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 2) and ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2):  #245 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_64[0]  #245 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_temp_64[1]  #245 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut_match_temp_65[0]  #245 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_temp_65[1]  #245 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_66, P)) and (_coconut.isinstance(_coconut_match_temp_67, P)) and (_coconut.isinstance(_coconut_match_temp_68, P)) and (_coconut.isinstance(_coconut_match_temp_69, P)):  #245 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_66, P, 'P', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_67, P, 'P', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_68, P, 'P', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_69, P, 'P', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                if (_coconut_match_temp_70 is not None) and (_coconut_match_temp_71 is not None) and (_coconut_match_temp_72 is not None) and (_coconut_match_temp_73 is not None):  #245 (line in Coconut source)
                                    _coconut_match_set_name_l1 = _coconut_match_temp_70[0]  #245 (line in Coconut source)
                                    _coconut_match_set_name_u1 = _coconut_match_temp_71[0]  #245 (line in Coconut source)
                                    _coconut_match_set_name_l2 = _coconut_match_temp_72[0]  #245 (line in Coconut source)
                                    _coconut_match_set_name_u2 = _coconut_match_temp_73[0]  #245 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                                        _coconut_match_check_8 = True  #245 (line in Coconut source)
            if _coconut_match_check_8:  #245 (line in Coconut source)
                l1 = _coconut_match_set_name_l1  #245 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #245 (line in Coconut source)
                l2 = _coconut_match_set_name_l2  #245 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #245 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #245 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def intersection:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)

                return _coconut_tail_call_of(fromCorners)(  #245 (line in Coconut source)
                    P(V2(max(l1.x, l2.x), max(l1.y, l2.y))), P(V2(min(u1.x, u2.x), min(u1.y, u2.y))))  #246 (line in Coconut source)

        if not _coconut_match_check_8:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2:  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_8 = True  #248 (line in Coconut source)
            if _coconut_match_check_8:  #248 (line in Coconut source)

                return emptyBox  #248 (line in Coconut source)



        if _coconut_match_check_8 is False:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def intersection:', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)




@_coconut_tco  #251 (line in Coconut source)
def union(x: BoundingBox, y: BoundingBox) -> BoundingBox:  #251 (line in Coconut source)
    """
    union :: BoundingBox v n -> BoundingBox v n -> BoundingBox v n
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(x.__mappend__)(y)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #251 (line in Coconut source)


def boxGrid(f: float, box: BoundingBox) -> T.List[Point]:  #258 (line in Coconut source)
    """
    boxGrid :: n -> BoundingBox v n -> [Point v n]
    -- points that are apart by f of its width and height
    """  #262 (line in Coconut source)
    if box.corners is None:  #263 (line in Coconut source)
        return []  #264 (line in Coconut source)
    (x0, y0), (x1, y1) = box.corners[0].unP, box.corners[1].unP  #265 (line in Coconut source)
    steps = [i * f for i in range(int(1 / f + 0.5) + 1)]  #266 (line in Coconut source)
    return [P(V2(x0 + s * (x1 - x0), y0 + t * (y1 - y0))) for s in steps for t in steps]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxGrid)  #258 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def boxQuery(box: BoundingBox) -> Query[Any]:  #270 (line in Coconut source)
    """
    -- which points are inside (Haskell's getQuery)
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(Query)(_coconut_base_compose(_coconut_partial(contains, box), (Any, 0, False)))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxQuery)  #270 (line in Coconut source)


__all__ = [  #277 (line in Coconut source)
    "BoundingBox",  #278 (line in Coconut source)
    "emptyBox",  #279 (line in Coconut source)
    "fromCorners",  #280 (line in Coconut source)
    "fromPoint",  #281 (line in Coconut source)
    "fromPoints",  #282 (line in Coconut source)
    "boundingBox",  #283 (line in Coconut source)
    "isEmptyBox",  #284 (line in Coconut source)
    "getCorners",  #285 (line in Coconut source)
    "getAllCorners",  #286 (line in Coconut source)
    "boxExtents",  #287 (line in Coconut source)
    "boxCenter",  #288 (line in Coconut source)
    "mCenterPoint",  #289 (line in Coconut source)
    "centerPoint",  #290 (line in Coconut source)
    "boxTransform",  #291 (line in Coconut source)
    "boxFit",  #292 (line in Coconut source)
    "contains",  #293 (line in Coconut source)
    "contains_",  #294 (line in Coconut source)
    "inside",  #295 (line in Coconut source)
    "inside_",  #296 (line in Coconut source)
    "outside",  #297 (line in Coconut source)
    "outside_",  #298 (line in Coconut source)
    "intersection",  #299 (line in Coconut source)
    "union",  #300 (line in Coconut source)
    "boxGrid",  #301 (line in Coconut source)
    "boxQuery"]  #302 (line in Coconut source)
