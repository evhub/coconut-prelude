#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c79dce9

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Brick/Forms.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Forms: forms, which edit the parts of a value with several widgets.

    form = newForm([
        labelled("Name: ") @@= editTextField(_name, "name", Just(1)),
        labelled("Age: ") @@= editShowableField(_age, "age", int),
        checkboxField(_member, "member", "Is a member"),
    ], User("", 0, False))

Draw it with renderForm, and pass events to handleFormEvent; tab goes from
field to field. The value is form.formState, which only has what's valid.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Brick.AttrMap import attrName  #19 (line in Coconut source)
from prelude.Brick.Focus import FocusRing  #20 (line in Coconut source)
from prelude.Brick.Focus import focusGetCurrent  #20 (line in Coconut source)
from prelude.Brick.Focus import focusNext  #20 (line in Coconut source)
from prelude.Brick.Focus import focusPrev  #20 (line in Coconut source)
from prelude.Brick.Focus import focusRing  #20 (line in Coconut source)
from prelude.Brick.Focus import focusSetCurrent  #20 (line in Coconut source)
from prelude.Brick.Types.Common import Location  #21 (line in Coconut source)
from prelude.Brick.Types.EventM import EventM  #22 (line in Coconut source)
from prelude.Brick.Types.EventM import get  #22 (line in Coconut source)
from prelude.Brick.Types.EventM import modify  #22 (line in Coconut source)
from prelude.Brick.Types.EventM import nestEventM_  #22 (line in Coconut source)
from prelude.Brick.Types.EventM import put  #22 (line in Coconut source)
from prelude.Brick.Types.Internal import BrickEvent  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseDown  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseUp  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import VtyEvent  #23 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #23 (line in Coconut source)
from prelude.Brick.Widgets.Core import clickable  #24 (line in Coconut source)
from prelude.Brick.Widgets.Core import forceAttr  #24 (line in Coconut source)
from prelude.Brick.Widgets.Core import putCursor  #24 (line in Coconut source)
from prelude.Brick.Widgets.Core import txt  #24 (line in Coconut source)
from prelude.Brick.Widgets.Core import vBox  #24 (line in Coconut source)
from prelude.Brick.Widgets.Core import visible  #24 (line in Coconut source)
from prelude.Brick.Widgets.Core import withDefAttr  #24 (line in Coconut source)
from prelude.Brick.Widgets.Edit import applyEdit  #25 (line in Coconut source)
from prelude.Brick.Widgets.Edit import editor  #25 (line in Coconut source)
from prelude.Brick.Widgets.Edit import getEditContents  #25 (line in Coconut source)
from prelude.Brick.Widgets.Edit import handleEditorEvent  #25 (line in Coconut source)
from prelude.Brick.Widgets.Edit import renderEditor  #25 (line in Coconut source)
from prelude.Brick.Widgets.List import List  #26 (line in Coconut source)
from prelude.Brick.Widgets.List import handleListEvent  #26 (line in Coconut source)
from prelude.Brick.Widgets.List import list_  #26 (line in Coconut source)
from prelude.Brick.Widgets.List import listMoveToElement  #26 (line in Coconut source)
from prelude.Brick.Widgets.List import listSelectedElement  #26 (line in Coconut source)
from prelude.Brick.Widgets.List import renderList  #26 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #29 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #30 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #31 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #32 (line in Coconut source)
from prelude.Data.Text.Zipper import clearZipper  #33 (line in Coconut source)
from prelude.Data.Text.Zipper import gotoEOF  #33 (line in Coconut source)
from prelude.Data.Text.Zipper import insertMany  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  #34 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBackTab  #34 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #34 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDown  #34 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KLeft  #34 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KRight  #34 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUp  #34 (line in Coconut source)
from prelude.Text.Read import readMaybe  #35 (line in Coconut source)
from prelude.Text.Show import show  #36 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_FormField(_coconut.typing.Tuple['_coconut_typevar_N_0', '_coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]', 'bool', '_coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]', '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_E_0, _coconut_typevar_N_0]):  #41 (line in Coconut source)
        __match_args__ = ('formFieldName', 'formFieldValidate', 'formFieldExternallyValid', 'formFieldRender', 'formFieldHandleEvent')  #41 (line in Coconut source)
        def __new__(cls,  #41 (line in Coconut source)
            formFieldName: '_coconut_typevar_N_0',  #42 (line in Coconut source)
            formFieldValidate: '_coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]',  #43 (line in Coconut source)
            formFieldExternallyValid: 'bool',  #44 (line in Coconut source)
            formFieldRender: '_coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]',  #45 (line in Coconut source)
            formFieldHandleEvent: '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def formFieldName(self) -> '_coconut_typevar_N_0':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def formFieldValidate(self) -> '_coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def formFieldExternallyValid(self) -> 'bool':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def formFieldRender(self) -> '_coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def formFieldHandleEvent(self) -> '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_FormField(_coconut.typing.NamedTuple("FormField", [("formFieldName", '_coconut_typevar_N_0'), ("formFieldValidate", '_coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]'), ("formFieldExternallyValid", 'bool'), ("formFieldRender", '_coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]'), ("formFieldHandleEvent", '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_E_0, _coconut_typevar_N_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class FormField(_coconut_data_fields_FormField[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_E_0, _coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_E_0, _coconut_typevar_N_0]):  #41 (line in Coconut source)
    """
    data FormField a b e n = FormField {formFieldName :: n, formFieldValidate :: b -> Maybe a,
        formFieldExternallyValid :: Bool, formFieldRender :: Bool -> b -> Widget n,
        formFieldHandleEvent :: BrickEvent n e -> EventM n b ()}
    -- a widget with the state b, that edits an a
    """  #53 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('formFieldName', 'formFieldValidate', 'formFieldExternallyValid', 'formFieldRender', 'formFieldHandleEvent')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        formFieldName: _coconut_typevar_N_0  #41 (line in Coconut source)
        formFieldValidate: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]  #41 (line in Coconut source)
        formFieldExternallyValid: bool  #41 (line in Coconut source)
        formFieldRender: _coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]  #41 (line in Coconut source)
        formFieldHandleEvent: _coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formFieldName, formFieldValidate, formFieldExternallyValid, formFieldRender, formFieldHandleEvent,) = _coconut.data_field_getters(5)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formFieldName', 'formFieldValidate', 'formFieldExternallyValid', 'formFieldRender', 'formFieldHandleEvent'))  #41 (line in Coconut source)

class _coconut_union_FormFieldVisibilityMode(_coconut.union_base):  #56 (line in Coconut source)
    """
    data FormFieldVisibilityMode = ShowFocusedFieldOnly | ShowCompositeField | ShowAugmentedField
    -- how much of what has the focus a viewport that it's in shows: just that,
    --  all of what edits the same part, or that with what @@= added
    """  #61 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ShowFocusedFieldOnly], _coconut.typing.Type[ShowCompositeField], _coconut.typing.Type[ShowAugmentedField]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormFieldVisibilityMode]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('ShowFocusedFieldOnly', 'ShowCompositeField', 'ShowAugmentedField')  #56 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FormFieldVisibilityMode'))(_coconut_union_FormFieldVisibilityMode)  #56 (line in Coconut source)
class ShowFocusedFieldOnly(_coconut_union_FormFieldVisibilityMode, _coconut.collections.namedtuple("ShowFocusedFieldOnly", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

class ShowCompositeField(_coconut_union_FormFieldVisibilityMode, _coconut.collections.namedtuple("ShowCompositeField", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class ShowAugmentedField(_coconut_union_FormFieldVisibilityMode, _coconut.collections.namedtuple("ShowAugmentedField", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)



if TYPE_CHECKING:  #56 (line in Coconut source)
    FormFieldVisibilityMode = ShowFocusedFieldOnly | ShowCompositeField | ShowAugmentedField  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_FormFieldVisibilityMode.__union_variants__ = (ShowFocusedFieldOnly, ShowCompositeField, ShowAugmentedField)  #56 (line in Coconut source)
    _coconut_union_FormFieldVisibilityMode.__union__ = _coconut_union_FormFieldVisibilityMode  #56 (line in Coconut source)
    FormFieldVisibilityMode = _coconut_union_FormFieldVisibilityMode  #56 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields_FormFieldState(_coconut.typing.Tuple['T.Any', 'Lens', '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', 'T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]', '_coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]', '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]', 'FormFieldVisibilityMode'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_1, _coconut_typevar_N_1]):  #67 (line in Coconut source)
        __match_args__ = ('formFieldState', 'formFieldLens', 'formFieldUpdate', 'formFields', 'formFieldRenderHelper', 'formFieldConcat', 'formFieldVisibilityMode')  #67 (line in Coconut source)
        def __new__(cls,  #67 (line in Coconut source)
            formFieldState: 'T.Any',  #68 (line in Coconut source)
            formFieldLens: 'Lens',  #69 (line in Coconut source)
            formFieldUpdate: '_coconut.typing.Callable[[T.Any, T.Any], T.Any]',  #70 (line in Coconut source)
            formFields: 'T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]',  #71 (line in Coconut source)
            formFieldRenderHelper: '_coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]',  #72 (line in Coconut source)
            formFieldConcat: '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]',  #73 (line in Coconut source)
            formFieldVisibilityMode: 'FormFieldVisibilityMode') -> 'FormFieldState[_coconut.typing.Any, _coconut_typevar_E_1, _coconut_typevar_N_1]':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def formFieldState(self) -> 'T.Any':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def formFieldLens(self) -> 'Lens':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def formFieldUpdate(self) -> '_coconut.typing.Callable[[T.Any, T.Any], T.Any]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def formFields(self) -> 'T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def formFieldRenderHelper(self) -> '_coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def formFieldConcat(self) -> '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def formFieldVisibilityMode(self) -> 'FormFieldVisibilityMode':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields_FormFieldState(_coconut.typing.NamedTuple("FormFieldState", [("formFieldState", 'T.Any'), ("formFieldLens", 'Lens'), ("formFieldUpdate", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("formFields", 'T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]'), ("formFieldRenderHelper", '_coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]'), ("formFieldConcat", '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]'), ("formFieldVisibilityMode", 'FormFieldVisibilityMode')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_1, _coconut_typevar_N_1]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class FormFieldState(_coconut_data_fields_FormFieldState[_coconut_typevar_S_0, _coconut_typevar_E_1, _coconut_typevar_N_1], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_1, _coconut_typevar_N_1]):  #67 (line in Coconut source)
    """data FormFieldState s e n -- the fields that edit one part of an s together"""  #76 (line in Coconut source)


#: a field, from the whole form's first value
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('formFieldState', 'formFieldLens', 'formFieldUpdate', 'formFields', 'formFieldRenderHelper', 'formFieldConcat', 'formFieldVisibilityMode')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        formFieldState: T.Any  #67 (line in Coconut source)
        formFieldLens: Lens  #67 (line in Coconut source)
        formFieldUpdate: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #67 (line in Coconut source)
        formFields: T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]  #67 (line in Coconut source)
        formFieldRenderHelper: _coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]  #67 (line in Coconut source)
        formFieldConcat: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]  #67 (line in Coconut source)
        formFieldVisibilityMode: FormFieldVisibilityMode  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formFieldState, formFieldLens, formFieldUpdate, formFields, formFieldRenderHelper, formFieldConcat, formFieldVisibilityMode,) = _coconut.data_field_getters(7)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    def __new__(cls,  #67 (line in Coconut source)
        formFieldState: T.Any,  #68 (line in Coconut source)
        formFieldLens: Lens,  #69 (line in Coconut source)
        formFieldUpdate: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #70 (line in Coconut source)
        formFields: T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...],  #71 (line in Coconut source)
        formFieldRenderHelper: _coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]=ident,  #72 (line in Coconut source)
        formFieldConcat: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]=vBox,  #73 (line in Coconut source)
        formFieldVisibilityMode: FormFieldVisibilityMode=ShowFocusedFieldOnly()) -> 'FormFieldState[_coconut.typing.Any, _coconut_typevar_E_1, _coconut_typevar_N_1]':  #74 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (formFieldState, formFieldLens, formFieldUpdate, formFields, formFieldRenderHelper, formFieldConcat, formFieldVisibilityMode))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2]}  #67 (line in Coconut source)
        _field_defaults = {"formFieldRenderHelper": __new__.__defaults__[0], "formFieldConcat": __new__.__defaults__[1], "formFieldVisibilityMode": __new__.__defaults__[2]}  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formFieldState', 'formFieldLens', 'formFieldUpdate', 'formFields', 'formFieldRenderHelper', 'formFieldConcat', 'formFieldVisibilityMode'))  #67 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    _MakeField = _coconut.TypeAliasType("_MakeField", '_coconut.typing.Callable[[_coconut_typevar_S_1], FormFieldState[_coconut_typevar_S_1, _coconut_typevar_E_2, _coconut_typevar_N_2]]', type_params=(_coconut_typevar_S_1, _coconut_typevar_E_2, _coconut_typevar_N_2,))  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    _MakeField = _coconut_type_alias('_MakeField', '_coconut.typing.Callable[[_coconut_typevar_S_1], FormFieldState[_coconut_typevar_S_1, _coconut_typevar_E_2, _coconut_typevar_N_2]]', _coconut.globals(), None, None, (_coconut_typevar_S_1, _coconut_typevar_E_2, _coconut_typevar_N_2,))  #80 (line in Coconut source)



_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #83 (line in Coconut source)
if TYPE_CHECKING:  #83 (line in Coconut source)
    class _coconut_data_fields_Form(_coconut.typing.Tuple['_coconut_typevar_S_2', 'FocusRing[_coconut_typevar_N_3]', 'T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]', '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3]):  #83 (line in Coconut source)
        __match_args__ = ('formState', 'formFocus', 'formFieldStates', 'formConcatAll')  #83 (line in Coconut source)
        def __new__(cls,  #83 (line in Coconut source)
            formState: '_coconut_typevar_S_2',  #84 (line in Coconut source)
            formFocus: 'FocusRing[_coconut_typevar_N_3]',  #85 (line in Coconut source)
            formFieldStates: 'T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]',  #86 (line in Coconut source)
            formConcatAll: '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]'):  #87 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def formState(self) -> '_coconut_typevar_S_2':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def formFocus(self) -> 'FocusRing[_coconut_typevar_N_3]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def formFieldStates(self) -> 'T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def formConcatAll(self) -> '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    class _coconut_data_fields_Form(_coconut.typing.NamedTuple("Form", [("formState", '_coconut_typevar_S_2'), ("formFocus", 'FocusRing[_coconut_typevar_N_3]'), ("formFieldStates", 'T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]'), ("formConcatAll", '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]')]), _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3]):  #83 (line in Coconut source)
        __slots__ = ()  #83 (line in Coconut source)
class Form(_coconut_data_fields_Form[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3]):  #83 (line in Coconut source)
    """data Form s e n = Form {formFocus :: FocusRing n, formState :: s, …}"""  #89 (line in Coconut source)


    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('formState', 'formFocus', 'formFieldStates', 'formConcatAll')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        formState: _coconut_typevar_S_2  #83 (line in Coconut source)
        formFocus: FocusRing[_coconut_typevar_N_3]  #83 (line in Coconut source)
        formFieldStates: T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]  #83 (line in Coconut source)
        formConcatAll: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formState, formFocus, formFieldStates, formConcatAll,) = _coconut.data_field_getters(4)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    def __new__(cls,  #83 (line in Coconut source)
        formState: _coconut_typevar_S_2,  #84 (line in Coconut source)
        formFocus: FocusRing[_coconut_typevar_N_3],  #85 (line in Coconut source)
        formFieldStates: T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...],  #86 (line in Coconut source)
        formConcatAll: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]=vBox):  #87 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (formState, formFocus, formFieldStates, formConcatAll))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #83 (line in Coconut source)
        _field_defaults = {"formConcatAll": __new__.__defaults__[0]}  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formState', 'formFocus', 'formFieldStates', 'formConcatAll'))  #83 (line in Coconut source)

_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #92 (line in Coconut source)

def newForm(fields: _coconut.typing.Iterable[_MakeField[_coconut_typevar_S_3, _coconut_typevar_E_4, _coconut_typevar_N_4]], state: _coconut_typevar_S_3) -> Form[_coconut_typevar_S_3, _coconut_typevar_E_4, _coconut_typevar_N_4]:  #92 (line in Coconut source)
    """newForm :: [s -> FormFieldState s e n] -> s -> Form s e n"""  #93 (line in Coconut source)
    _coconut_where_states_0 = tuple((make(state) for make in fields))  #95 (line in Coconut source)


    return Form(state, focusRing([name for made in _coconut_where_states_0 for name in _names(made)]), _coconut_where_states_0)  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newForm)  #92 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #98 (line in Coconut source)

def _names(made: FormFieldState[T.Any, T.Any, _coconut_typevar_N_5]) -> T.List[_coconut_typevar_N_5]:  #98 (line in Coconut source)
    return [f.formFieldName for f in made.formFields]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #98 (line in Coconut source)


def _coconut_op_U40_U40_U3d(helper: _coconut.typing.Callable[[Widget[T.Any]], Widget[T.Any]],  #102 (line in Coconut source)
    make: _MakeField[T.Any, T.Any, T.Any]) -> _MakeField[T.Any, T.Any, T.Any]:  #103 (line in Coconut source)
    """
    (@@=) :: (Widget n -> Widget n) -> (s -> FormFieldState s e n) -> s -> FormFieldState s e n
    -- adds something to a field, such as a label
    """  #107 (line in Coconut source)
    return _coconut_base_compose(make, ((lambda made: made._replace(formFieldRenderHelper=_coconut_base_compose(made.formFieldRenderHelper, (helper, 0, False)))), 0, False))  #108 (line in Coconut source)


# Changing a form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U40_U3d)  #101 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def updateFormState(state: _coconut_typevar_S_4, form: Form[_coconut_typevar_S_4, _coconut_typevar_E_5, _coconut_typevar_N_6]) -> Form[_coconut_typevar_S_4, _coconut_typevar_E_5, _coconut_typevar_N_6]:  #114 (line in Coconut source)
    """updateFormState :: s -> Form s e n -> Form s e n -- the value, and what's shown of it"""  #115 (line in Coconut source)
    return _coconut_tail_call_of(form._replace)(formState=state, formFieldStates=tuple(  #116 (line in Coconut source)
        (made._replace(formFieldState=made.formFieldUpdate(view(made.formFieldLens, state), made.formFieldState))  #117 (line in Coconut source)
        for made in form.formFieldStates)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateFormState)  #114 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def setFormFocus(name: _coconut_typevar_N_7, form: Form[_coconut_typevar_S_5, _coconut_typevar_E_6, _coconut_typevar_N_7]) -> Form[_coconut_typevar_S_5, _coconut_typevar_E_6, _coconut_typevar_N_7]:  #122 (line in Coconut source)
    """setFormFocus :: Eq n => n -> Form s e n -> Form s e n"""  #123 (line in Coconut source)
    return _coconut_tail_call_of(_refocused)(_coconut_partial(focusSetCurrent, name), form)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFormFocus)  #122 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def _refocused(func: _coconut.typing.Callable[[FocusRing[_coconut_typevar_N_8]], FocusRing[_coconut_typevar_N_8]], form: Form[_coconut_typevar_S_6, _coconut_typevar_E_7, _coconut_typevar_N_8]) -> Form[_coconut_typevar_S_6, _coconut_typevar_E_7, _coconut_typevar_N_8]:  #127 (line in Coconut source)
    return _coconut_tail_call_of(form._replace)(formFocus=func(form.formFocus))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refocused)  #127 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #131 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #131 (line in Coconut source)
_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def setFormConcat(join: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_9]]], Widget[_coconut_typevar_N_9]], form: Form[_coconut_typevar_S_7, _coconut_typevar_E_8, _coconut_typevar_N_9]) -> Form[_coconut_typevar_S_7, _coconut_typevar_E_8, _coconut_typevar_N_9]:  #131 (line in Coconut source)
    """setFormConcat :: ([Widget n] -> Widget n) -> Form s e n -> Form s e n -- how its fields are put together"""  #132 (line in Coconut source)
    return _coconut_tail_call_of(form._replace)(formConcatAll=join)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFormConcat)  #131 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def setFieldConcat(  #136 (line in Coconut source)
    join: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_10]]], Widget[_coconut_typevar_N_10]], made: FormFieldState[_coconut_typevar_S_8, _coconut_typevar_E_9, _coconut_typevar_N_10]  #137 (line in Coconut source)
    ) -> FormFieldState[_coconut_typevar_S_8, _coconut_typevar_E_9, _coconut_typevar_N_10]:  #138 (line in Coconut source)
    """setFieldConcat :: ([Widget n] -> Widget n) -> FormFieldState s e n -> FormFieldState s e n"""  #139 (line in Coconut source)
    return _coconut_tail_call_of(made._replace)(formFieldConcat=join)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFieldConcat)  #136 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #143 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #143 (line in Coconut source)
_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def _change_field(  #143 (line in Coconut source)
    name: _coconut_typevar_N_11, func: _coconut.typing.Callable[[FormFieldState[_coconut_typevar_S_9, _coconut_typevar_E_10, _coconut_typevar_N_11]], FormFieldState[_coconut_typevar_S_9, _coconut_typevar_E_10, _coconut_typevar_N_11]], form: Form[_coconut_typevar_S_9, _coconut_typevar_E_10, _coconut_typevar_N_11]  #144 (line in Coconut source)
    ) -> Form[_coconut_typevar_S_9, _coconut_typevar_E_10, _coconut_typevar_N_11]:  #145 (line in Coconut source)
    return _coconut_tail_call_of(form._replace)(formFieldStates=tuple(  #146 (line in Coconut source)
        (func(made) if name in _names(made) else made for made in form.formFieldStates)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_field)  #143 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def setFieldVisibilityMode(name: _coconut_typevar_N_12, mode: FormFieldVisibilityMode, form: Form[_coconut_typevar_S_10, _coconut_typevar_E_11, _coconut_typevar_N_12]) -> Form[_coconut_typevar_S_10, _coconut_typevar_E_11, _coconut_typevar_N_12]:  #151 (line in Coconut source)
    """setFieldVisibilityMode :: Eq n => n -> FormFieldVisibilityMode -> Form s e n -> Form s e n"""  #152 (line in Coconut source)
    return _coconut_tail_call_of(_change_field)(name, _coconut.operator.methodcaller("_replace", formFieldVisibilityMode=mode), form)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFieldVisibilityMode)  #151 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def setFieldValid(valid: bool, name: _coconut_typevar_N_13, form: Form[_coconut_typevar_S_11, _coconut_typevar_E_12, _coconut_typevar_N_13]) -> Form[_coconut_typevar_S_11, _coconut_typevar_E_12, _coconut_typevar_N_13]:  #156 (line in Coconut source)
    """
    setFieldValid :: Eq n => Bool -> n -> Form s e n -> Form s e n
    -- for what a field can't check itself, such as if it agrees with another
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_change_field)(name, lambda made: made._replace(formFields=tuple(  #161 (line in Coconut source)
        (f._replace(formFieldExternallyValid=valid) if f.formFieldName == name else f for f in made.formFields)))  #162 (line in Coconut source)
        , form)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFieldValid)  #156 (line in Coconut source)


def _is_valid(f: FormField[T.Any, T.Any, T.Any, T.Any], state: T.Any) -> bool:  #166 (line in Coconut source)
    return f.formFieldExternallyValid and (isinstance)(f.formFieldValidate(state), Just)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_valid)  #166 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #170 (line in Coconut source)

def invalidFields(form: Form[T.Any, T.Any, _coconut_typevar_N_14]) -> T.List[_coconut_typevar_N_14]:  #170 (line in Coconut source)
    """invalidFields :: Form s e n -> [n]"""  #171 (line in Coconut source)
    return [  #172 (line in Coconut source)
        f.formFieldName  #173 (line in Coconut source)
        for made in form.formFieldStates  #174 (line in Coconut source)
        for f in made.formFields  #175 (line in Coconut source)
        if not _is_valid(f, made.formFieldState)]  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invalidFields)  #170 (line in Coconut source)


def allFieldsValid(form: Form[T.Any, T.Any, T.Any]) -> bool:  #180 (line in Coconut source)
    """allFieldsValid :: Form s e n -> Bool"""  #181 (line in Coconut source)
    return not invalidFields(form)  #182 (line in Coconut source)


# Kinds of fields:

#: formAttr, invalidFormInputAttr, focusedFormInputAttr :: AttrName
if not TYPE_CHECKING: _coconut_lazy_annotate_def(allFieldsValid)  #180 (line in Coconut source)


formAttr = attrName("brickForm")  #188 (line in Coconut source)
invalidFormInputAttr = formAttr + attrName("invalidInput")  #189 (line in Coconut source)
focusedFormInputAttr = formAttr + attrName("focusedInput")  #190 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _option(marks: str, chosen: bool, label: str, name: T.Any, focused: bool) -> Widget[T.Any]:  #193 (line in Coconut source)
    """Such as [X] for True; the marks are its three characters."""  #194 (line in Coconut source)
    shown = txt(f"{marks[0]}{marks[1] if chosen else ' '}{marks[2]} {label}")  #195 (line in Coconut source)
    return _coconut_tail_call_of(clickable)(name, withDefAttr(  #196 (line in Coconut source)
        focusedFormInputAttr, putCursor(name, Location(1, 0), shown)  #197 (line in Coconut source)
        ) if focused else shown)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #193 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def _on_choice(  #201 (line in Coconut source)
    name: T.Any, action: EventM[T.Any, _coconut_typevar_A_1, Unit], event: BrickEvent[T.Any, T.Any]  #202 (line in Coconut source)
    ) -> EventM[T.Any, _coconut_typevar_A_1, Unit]:  #203 (line in Coconut source)
    """If it's clicked, or space is pressed."""  #204 (line in Coconut source)
    _coconut_case_match_to_0 = event  #205 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #206 (line in Coconut source)
        _coconut_match_set_name_clicked = _coconut_sentinel  #206 (line in Coconut source)
        clicked = _coconut_sentinel  #206 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, MouseDown):  #206 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, MouseDown, 'MouseDown', 4)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #206 (line in Coconut source)
            _coconut_match_set_name_clicked = _coconut_match_temp_0[0]  #206 (line in Coconut source)
            _coconut_case_match_check_0 = True  #206 (line in Coconut source)
    if _coconut_case_match_check_0:  #206 (line in Coconut source)
        clicked = _coconut_match_set_name_clicked  #206 (line in Coconut source)
    if _coconut_case_match_check_0 and not (clicked == name):  #206 (line in Coconut source)
        _coconut_case_match_check_0 = False  #206 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            assert clicked == name  #206 (line in Coconut source)
        return action  #206 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #207 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, VtyEvent):  #207 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #207 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, EvKey):  #207 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #207 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #207 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3[1]  #207 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_4, KChar)) and ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 0):  #207 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                            if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == " "):  #207 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #207 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #207 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case VtyEvent(EvKey(KChar(" "), ())) = action\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #207 (line in Coconut source)
            return action  #207 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_choice)  #201 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def checkboxField(part: Lens, name: _coconut_typevar_N_15, label: str) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_15]:  #211 (line in Coconut source)
    """checkboxField :: (Ord n, Show n) => Lens' s Bool -> n -> Text -> s -> FormFieldState s e n"""  #212 (line in Coconut source)
    return _coconut_tail_call_of(checkboxCustomField)("[", "X", "]", part, name, label)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkboxField)  #211 (line in Coconut source)


_coconut_typevar_N_16 = _coconut.typing.TypeVar("_coconut_typevar_N_16", infer_variance=True)  #216 (line in Coconut source)

def checkboxCustomField(  #216 (line in Coconut source)
    left: str, check: str, right: str, part: Lens, name: _coconut_typevar_N_16, label: str  #217 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_16]:  #218 (line in Coconut source)
    """
    checkboxCustomField :: (Ord n, Show n) =>
        Char -> Char -> Char -> Lens' s Bool -> n -> Text -> s -> FormFieldState s e n
    """  #222 (line in Coconut source)
    return lambda state: FormFieldState(view(part, state), part, lambda new, _: new, (FormField(  #223 (line in Coconut source)
        name,  #224 (line in Coconut source)
        Just,  #225 (line in Coconut source)
        True,  #226 (line in Coconut source)
        lambda focused, on: _option(left + check + right, on, label, name, focused),  #227 (line in Coconut source)
        _coconut_partial(_on_choice, name, modify((_coconut.operator.not_)))),))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkboxCustomField)  #216 (line in Coconut source)


_coconut_typevar_N_17 = _coconut.typing.TypeVar("_coconut_typevar_N_17", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def radioField(part: Lens, options: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut_typevar_N_17, str])]) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_17]:  #232 (line in Coconut source)
    """
    radioField :: (Ord n, Show n, Eq a) => Lens' s a -> [(a, n, Text)] -> s -> FormFieldState s e n
    -- each value, with a name and a label
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(radioCustomField)("[", "*", "]", part, options)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radioField)  #232 (line in Coconut source)


_coconut_typevar_N_18 = _coconut.typing.TypeVar("_coconut_typevar_N_18", infer_variance=True)  #240 (line in Coconut source)

def radioCustomField(  #240 (line in Coconut source)
    left: str, check: str, right: str, part: Lens, options: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut_typevar_N_18, str])]  #241 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_18]:  #242 (line in Coconut source)
    """
    radioCustomField :: (Ord n, Show n, Eq a) =>
        Char -> Char -> Char -> Lens' s a -> [(a, n, Text)] -> s -> FormFieldState s e n
    """  #246 (line in Coconut source)
    def option(value: T.Any, name: _coconut_typevar_N_18, label: str) -> FormField[T.Any, T.Any, T.Any, _coconut_typevar_N_18]:  #247 (line in Coconut source)
        return FormField(  #247 (line in Coconut source)
            name,  #248 (line in Coconut source)
            Just,  #249 (line in Coconut source)
            True,  #250 (line in Coconut source)
            lambda focused, now: _option(left + check + right, now == value, label, name, focused),  #251 (line in Coconut source)
            _coconut_partial(_on_choice, name, put(value)))  #252 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(option, None, lambda: {"T": lambda: T, "_coconut_typevar_N_18": lambda: _coconut_typevar_N_18, "str": lambda: str, "FormField": lambda: FormField})  #247 (line in Coconut source)


    fields = tuple((option(*entry) for entry in options))  #255 (line in Coconut source)
    return lambda state: FormFieldState(view(part, state), part, lambda new, _: new, fields)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radioCustomField)  #240 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_N_19 = _coconut.typing.TypeVar("_coconut_typevar_N_19", infer_variance=True)  #259 (line in Coconut source)

def listField(  #259 (line in Coconut source)
    options: _coconut.typing.Callable[[_coconut_typevar_S_12], _coconut.typing.Iterable[_coconut_typevar_A_2]], part: Lens, draw: _coconut.typing.Callable[[bool, _coconut_typevar_A_2], Widget[_coconut_typevar_N_19]], item_height: int, name:  #260 (line in Coconut source)
    _coconut_typevar_N_19) -> _MakeField[_coconut_typevar_S_12, T.Any, _coconut_typevar_N_19]:  #261 (line in Coconut source)
    """
    listField :: (Ord n, Show n, Eq a) =>
        (s -> Vector a) -> Lens' s (Maybe a) -> (Bool -> a -> Widget n) -> Int -> n -> s -> FormFieldState s e n
    """  #265 (line in Coconut source)

    @_coconut_tco  #267 (line in Coconut source)
    def selecting(chosen: Maybe[_coconut_typevar_A_2], entries: List[_coconut_typevar_N_19, _coconut_typevar_A_2]) -> List[_coconut_typevar_N_19, _coconut_typevar_A_2]:  #267 (line in Coconut source)
        if (isinstance)(chosen, Just):  #268 (line in Coconut source)
            return _coconut_tail_call_of(listMoveToElement)(chosen.x, entries)  #268 (line in Coconut source)
        return entries  #268 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(selecting, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2, "List": lambda: List, "_coconut_typevar_N_19": lambda: _coconut_typevar_N_19})  #267 (line in Coconut source)


    @_coconut_tco  #270 (line in Coconut source)
    def selected(entries: List[_coconut_typevar_N_19, _coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #270 (line in Coconut source)
        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #270 (line in Coconut source)
        else:  #270 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #270 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
                _coconut_match_check_0 = False  #270 (line in Coconut source)
                if TYPE_CHECKING:  #270 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #270 (line in Coconut source)
                    x = _coconut_sentinel  #270 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
                if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #270 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #270 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[1]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_0 = True  #270 (line in Coconut source)
                if _coconut_match_check_0:  #270 (line in Coconut source)
                    x = _coconut_match_set_name_x  #270 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #270 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def selected(entries: List[N, A]) -> Maybe[A] = listSelectedElement(entries).__fmap__((def ((_, x)) => x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #270 (line in Coconut source)
                if _coconut_match_check_0 is False:  #270 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def selected(entries: List[N, A]) -> Maybe[A] = listSelectedElement(entries).__fmap__((def ((_, x)) => x))', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)
                return x  #270 (line in Coconut source)

        return _coconut_tail_call_of(listSelectedElement(entries).__fmap__)((((lambda _coconut_lambda_arg_0: ([(x) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #270 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(selected, None, lambda: {"List": lambda: List, "_coconut_typevar_N_19": lambda: _coconut_typevar_N_19, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2, "Maybe": lambda: Maybe})  #270 (line in Coconut source)


    def make(state: _coconut_typevar_S_12) -> FormFieldState[_coconut_typevar_S_12, T.Any, _coconut_typevar_N_19]:  #272 (line in Coconut source)
        everything = list_(name, options(state), item_height)  #273 (line in Coconut source)
        of_state = lens(  #274 (line in Coconut source)
            lambda now: selecting(view(part, now), everything), lambda now, entries: set(part, selected(entries), now))  #275 (line in Coconut source)
        return FormFieldState(  #277 (line in Coconut source)
            view(of_state, state), of_state, lambda new, old: selecting(selected(new), old), (FormField(  #278 (line in Coconut source)
                name,  #279 (line in Coconut source)
                Just,  #280 (line in Coconut source)
                True,  #281 (line in Coconut source)
                lambda focused, entries: renderList(draw, focused, entries),  #282 (line in Coconut source)
                lambda event: handleListEvent(event.event) if (isinstance)(event, VtyEvent) else pure(())),))  #283 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(make, None, lambda: {"_coconut_typevar_S_12": lambda: _coconut_typevar_S_12, "FormFieldState": lambda: FormFieldState, "T": lambda: T, "_coconut_typevar_N_19": lambda: _coconut_typevar_N_19})  #272 (line in Coconut source)


    return make  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listField)  #259 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_N_20 = _coconut.typing.TypeVar("_coconut_typevar_N_20", infer_variance=True)  #290 (line in Coconut source)

def editField(  #290 (line in Coconut source)
    part: Lens,  #291 (line in Coconut source)
    name: _coconut_typevar_N_20,  #292 (line in Coconut source)
    limit: Maybe[int],  #293 (line in Coconut source)
    shown: _coconut.typing.Callable[[_coconut_typevar_A_3], str],  #294 (line in Coconut source)
    parse: _coconut.typing.Callable[[T.List[str]], Maybe[_coconut_typevar_A_3]],  #295 (line in Coconut source)
    draw: _coconut.typing.Callable[[T.List[str]], Widget[_coconut_typevar_N_20]],  #296 (line in Coconut source)
    around: _coconut.typing.Callable[[Widget[_coconut_typevar_N_20]], Widget[_coconut_typevar_N_20]],  #297 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_20]:  #298 (line in Coconut source)
    """
    editField :: (Ord n, Show n) => Lens' s a -> n -> Maybe Int -> (a -> Text) -> ([Text] -> Maybe a) ->
        ([Text] -> Widget n) -> (Widget n -> Widget n) -> s -> FormFieldState s e n
    -- edits text: with how many lines there can be, the text of a value, the
    --  value of the text's lines, how to draw them, and what to put around that
    """  #304 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def updated(new: _coconut_typevar_A_3, e: T.Any) -> T.Any:  #306 (line in Coconut source)
        _coconut_where_text_0 = shown(new)  #308 (line in Coconut source)

        if _coconut_where_text_0 == "\n".join(getEditContents(e)):  #307 (line in Coconut source)
            return e  #307 (line in Coconut source)
        return _coconut_tail_call_of(applyEdit)(_coconut_base_compose(clearZipper, (_coconut_partial(insertMany, _coconut_where_text_0), 0, False)), e)  #307 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(updated, None, lambda: {"_coconut_typevar_A_3": lambda: _coconut_typevar_A_3, "T": lambda: T})  #306 (line in Coconut source)


    return lambda state: FormFieldState(  #310 (line in Coconut source)
        applyEdit(gotoEOF, editor(name, limit, shown(view(part, state)))), part, updated, (FormField(  #311 (line in Coconut source)
            name,  #312 (line in Coconut source)
            _coconut_base_compose(getEditContents, (parse, 0, False)), True,  #313 (line in Coconut source)
            lambda focused, e: around(renderEditor(draw, focused, e)),  #315 (line in Coconut source)
            handleEditorEvent),))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editField)  #290 (line in Coconut source)


_joined = "\n".join  #321 (line in Coconut source)


_coconut_typevar_N_21 = _coconut.typing.TypeVar("_coconut_typevar_N_21", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def editTextField(part: Lens, name: _coconut_typevar_N_21, limit: Maybe[int]) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_21]:  #324 (line in Coconut source)
    """editTextField :: (Ord n, Show n) => Lens' s Text -> n -> Maybe Int -> s -> FormFieldState s e n"""  #325 (line in Coconut source)
    return _coconut_tail_call_of(editField)(part, name, limit, ident, _coconut_base_compose(_joined, (Just, 0, False)), _coconut_base_compose(_joined, (txt, 0, False)), ident)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editTextField)  #324 (line in Coconut source)


_coconut_typevar_N_22 = _coconut.typing.TypeVar("_coconut_typevar_N_22", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def editPasswordField(part: Lens, name: _coconut_typevar_N_22) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_22]:  #329 (line in Coconut source)
    """editPasswordField :: (Ord n, Show n) => Lens' s Text -> n -> s -> FormFieldState s e n -- shown as asterisks"""  #330 (line in Coconut source)
    return _coconut_tail_call_of(editField)(part, name, Just(1), ident, _coconut_base_compose("".join, (Just, 0, False)), lambda lines: txt("*" * len("".join(lines))), ident)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editPasswordField)  #329 (line in Coconut source)


_coconut_typevar_N_23 = _coconut.typing.TypeVar("_coconut_typevar_N_23", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def editShowableField(part: Lens, name: _coconut_typevar_N_23, typ: T.Any) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_23]:  #334 (line in Coconut source)
    """
    editShowableField :: (Ord n, Show n, Read a, Show a) => Lens' s a -> n -> s -> FormFieldState s e n
    -- of this type, as show and read have it
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(editShowableFieldWithValidate)(part, name, typ, const(True))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editShowableField)  #334 (line in Coconut source)


_coconut_typevar_N_24 = _coconut.typing.TypeVar("_coconut_typevar_N_24", infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def editShowableFieldWithValidate(  #342 (line in Coconut source)
    part: Lens, name: _coconut_typevar_N_24, typ: T.Any, valid: _coconut.typing.Callable[[T.Any], bool]  #343 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_24]:  #344 (line in Coconut source)
    """
    editShowableFieldWithValidate :: (Ord n, Show n, Read a, Show a) =>
        Lens' s a -> n -> (a -> Bool) -> s -> FormFieldState s e n
    """  #348 (line in Coconut source)

    @_coconut_tco  #350 (line in Coconut source)
    def parse(lines: T.List[str]) -> Maybe[T.Any]:  #350 (line in Coconut source)
        return _coconut_tail_call_of(readMaybe(_joined(lines), typ).__bind__)(lambda x: Just(x) if valid(x) else nothing)  #351 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "str": lambda: str, "Maybe": lambda: Maybe})  #350 (line in Coconut source)


    return _coconut_tail_call_of(editField)(part, name, Just(1), show, parse, _coconut_base_compose(_joined, (txt, 0, False)), ident)  #353 (line in Coconut source)


# Drawing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editShowableFieldWithValidate)  #342 (line in Coconut source)


_coconut_typevar_N_25 = _coconut.typing.TypeVar("_coconut_typevar_N_25", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def renderForm(form: Form[T.Any, T.Any, _coconut_typevar_N_25]) -> Widget[_coconut_typevar_N_25]:  #359 (line in Coconut source)
    """renderForm :: Eq n => Form s e n -> Widget n"""  #360 (line in Coconut source)
    return _coconut_tail_call_of(form.formConcatAll)([renderFormFieldState(form.formFocus, made) for made in form.formFieldStates])  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderForm)  #359 (line in Coconut source)


_coconut_typevar_N_26 = _coconut.typing.TypeVar("_coconut_typevar_N_26", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def renderFormFieldState(ring: FocusRing[_coconut_typevar_N_26], made: FormFieldState[T.Any, T.Any, _coconut_typevar_N_26]) -> Widget[_coconut_typevar_N_26]:  #364 (line in Coconut source)
    """renderFormFieldState :: Eq n => FocusRing n -> FormFieldState s e n -> Widget n"""  #365 (line in Coconut source)
    current = focusGetCurrent(ring)  #366 (line in Coconut source)
    mode = made.formFieldVisibilityMode  #367 (line in Coconut source)
    has_focus = any((current == Just(name) for name in _names(made)))  #368 (line in Coconut source)

    @_coconut_tco  #370 (line in Coconut source)
    def draw(f: FormField[T.Any, T.Any, T.Any, _coconut_typevar_N_26]) -> Widget[_coconut_typevar_N_26]:  #370 (line in Coconut source)
        focused = current == Just(f.formFieldName)  #371 (line in Coconut source)
        shown = f.formFieldRender(focused, made.formFieldState)  #372 (line in Coconut source)
        marked = shown if _is_valid(f, made.formFieldState) else forceAttr(invalidFormInputAttr, shown)  #373 (line in Coconut source)
        if focused and mode == ShowFocusedFieldOnly():  #374 (line in Coconut source)
            return _coconut_tail_call_of(visible)(marked)  #374 (line in Coconut source)
        return marked  #374 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"FormField": lambda: FormField, "T": lambda: T, "_coconut_typevar_N_26": lambda: _coconut_typevar_N_26, "Widget": lambda: Widget})  #370 (line in Coconut source)


    together = made.formFieldConcat([draw(f) for f in made.formFields])  #376 (line in Coconut source)
    helped = made.formFieldRenderHelper(  #377 (line in Coconut source)
        visible(together) if has_focus and mode == ShowCompositeField() else together)  #378 (line in Coconut source)
    if has_focus and mode == ShowAugmentedField():  #380 (line in Coconut source)
        return _coconut_tail_call_of(visible)(helped)  #380 (line in Coconut source)
    return helped  #380 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFormFieldState)  #364 (line in Coconut source)


_coconut_typevar_S_13 = _coconut.typing.TypeVar("_coconut_typevar_S_13", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_N_27 = _coconut.typing.TypeVar("_coconut_typevar_N_27", infer_variance=True)  #386 (line in Coconut source)

@do  #386 (line in Coconut source)
async def handleFormEvent(event: BrickEvent[_coconut_typevar_N_27, _coconut_typevar_E_13]) -> EventM[_coconut_typevar_N_27, Form[_coconut_typevar_S_13, _coconut_typevar_E_13, _coconut_typevar_N_27], Unit]:  #387 (line in Coconut source)
    """
    handleFormEvent :: Eq n => BrickEvent n e -> EventM n (Form s e n) ()
    -- tab and backtab go to another field, and so do the arrow keys for the
    --  options of one that has several; anything else is for the field with
    --  the focus, or the one that was clicked
    """  #393 (line in Coconut source)
    form: Form[_coconut_typevar_S_13, _coconut_typevar_E_13, _coconut_typevar_N_27] = await get  #394 (line in Coconut source)
    current = focusGetCurrent(form.formFocus)  #395 (line in Coconut source)
    _coconut_case_match_to_1 = (event, current)  #396 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #397 (line in Coconut source)
    if TYPE_CHECKING:  #397 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #397 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #397 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_case_match_to_1[0]  #397 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_8, VtyEvent):  #397 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #397 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #397 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_temp_9[0]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, EvKey):  #397 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #397 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #397 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #397 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[1]  #397 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_12, KChar)) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 0):  #397 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #397 (line in Coconut source)
                            if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[0] == "\t"):  #397 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #397 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #397 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (VtyEvent(EvKey(KChar("\\t"), ())), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #397 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #397 (line in Coconut source)
        return modify(_coconut_partial(_refocused, focusNext))  #398 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #399 (line in Coconut source)
        if not TYPE_CHECKING:  #399 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence)) else -1  #399 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #399 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #399 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_1[0]  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, VtyEvent):  #399 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #399 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #399 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, EvKey):  #399 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #399 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_temp_18[0]  #399 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_18[1]  #399 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_19, KBackTab)) and ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 0):  #399 (line in Coconut source)
                                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, KBackTab, 'KBackTab', 0)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                                    if _coconut_match_temp_21 is not None:  #399 (line in Coconut source)
                                        _coconut_case_match_check_1 = True  #399 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #399 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (VtyEvent(EvKey(KBackTab(), ())), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #399 (line in Coconut source)
            return modify(_coconut_partial(_refocused, focusPrev))  #400 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #401 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #401 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #401 (line in Coconut source)
                name = _coconut_sentinel  #401 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #401 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_1[0]  #401 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, MouseDown):  #401 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, MouseDown, 'MouseDown', 4)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #401 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_23[0]  #401 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #401 (line in Coconut source)
            if _coconut_case_match_check_1:  #401 (line in Coconut source)
                name = _coconut_match_set_name_name  #401 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #401 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (MouseDown(name, _, _, _), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #401 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #401 (line in Coconut source)
            await modify(_coconut_partial(setFormFocus, name))  #402 (line in Coconut source)
            return _handle_field(event, name)  #403 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #404 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #404 (line in Coconut source)
            if TYPE_CHECKING:  #404 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #404 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #404 (line in Coconut source)
                name = _coconut_sentinel  #404 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #404 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_case_match_to_1[0]  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, MouseUp):  #404 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, MouseUp, 'MouseUp', 3)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #404 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[0]  #404 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #404 (line in Coconut source)
            if _coconut_case_match_check_1:  #404 (line in Coconut source)
                name = _coconut_match_set_name_name  #404 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #404 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (MouseUp(name, _, _), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #404 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #404 (line in Coconut source)
            await modify(_coconut_partial(setFormFocus, name))  #405 (line in Coconut source)
            return _handle_field(event, name)  #406 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #407 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #407 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #407 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #407 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_sentinel  #407 (line in Coconut source)
                key = _coconut_sentinel  #407 (line in Coconut source)
                name = _coconut_sentinel  #407 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #407 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_case_match_to_1[0]  #407 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_case_match_to_1[1]  #407 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_27, VtyEvent)) and (_coconut.isinstance(_coconut_match_temp_28, Just)):  #407 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Just, 'Just', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #407 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29[0]  #407 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_30[0]  #407 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_31, EvKey):  #407 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #407 (line in Coconut source)
                                _coconut_match_set_name_key = _coconut_match_temp_32[0]  #407 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_32[0]  #407 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_32[1]  #407 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 0):  #407 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #407 (line in Coconut source)
            if _coconut_case_match_check_1:  #407 (line in Coconut source)
                _coconut_case_match_check_1 = False  #407 (line in Coconut source)
                if not _coconut_case_match_check_1:  #407 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, KUp):  #407 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_26, KUp, 'KUp', 0)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #407 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #407 (line in Coconut source)

                if not _coconut_case_match_check_1:  #407 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_26  #407 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, KDown):  #407 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, KDown, 'KDown', 0)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #407 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #407 (line in Coconut source)

                if not _coconut_case_match_check_1:  #407 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_26  #407 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, KLeft):  #407 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, KLeft, 'KLeft', 0)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #407 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #407 (line in Coconut source)

                if not _coconut_case_match_check_1:  #407 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_26  #407 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, KRight):  #407 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, KRight, 'KRight', 0)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #407 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #407 (line in Coconut source)


            if _coconut_case_match_check_1:  #407 (line in Coconut source)
                key = _coconut_match_set_name_key  #407 (line in Coconut source)
                name = _coconut_match_set_name_name  #407 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #407 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (VtyEvent(EvKey((KUp() or KDown() or KLeft() or KRight()) as key, ())), Just(name)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #407 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #407 (line in Coconut source)
            group = next((  #408 (line in Coconut source)
                _names(made) for made in form.formFieldStates if len(made.formFields) > 1 and name in _names(made))  #409 (line in Coconut source)
                , None)  #410 (line in Coconut source)
            if group is None:  #411 (line in Coconut source)
                return _handle_field(event, name)  #412 (line in Coconut source)
            step = 1 if (isinstance)(key, (KDown, KRight)) else -1  #413 (line in Coconut source)
            return modify(_coconut_partial(setFormFocus, group[(group.index(name) + step) % len(group)]))  #414 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #415 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #415 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #415 (line in Coconut source)
                name = _coconut_sentinel  #415 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #415 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_case_match_to_1[1]  #415 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Just):  #415 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #415 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_42[0]  #415 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #415 (line in Coconut source)
            if _coconut_case_match_check_1:  #415 (line in Coconut source)
                name = _coconut_match_set_name_name  #415 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #415 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(name)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #415 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #415 (line in Coconut source)
            return _handle_field(event, name)  #416 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #417 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #417 (line in Coconut source)
            if TYPE_CHECKING:  #417 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #417 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #417 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_case_match_to_1[1]  #417 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Nothing):  #417 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #417 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #417 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #417 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #417 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Nothing()):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #417 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #417 (line in Coconut source)
            return pure(())  #418 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #396 (line in Coconut source)
        if TYPE_CHECKING:  #396 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #396 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 2:  #396 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_1[0]  #396 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut_case_match_to_1[1]  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(MouseUp, 3)[0] or MouseUp):  #396 (line in Coconut source)
                    _coconut.match_already_handled()  #396 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(VtyEvent, 1)[0] or VtyEvent):  #396 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #396 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.fields_of(VtyEvent)(_coconut_exhaustiveness_field_0)[0]  #396 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(EvKey, 2)[0] or EvKey):  #396 (line in Coconut source)
                        _coconut_exhaustiveness_field_3 = _coconut.fields_of(EvKey)(_coconut_exhaustiveness_field_2)[0]  #396 (line in Coconut source)
                        _coconut_exhaustiveness_field_4 = _coconut.fields_of(EvKey)(_coconut_exhaustiveness_field_2)[1]  #396 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KChar, 1)[0] or KChar) and (_coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KBackTab, 0)[0] or KBackTab) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KUp, 0)[0] or KUp) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight)) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KBackTab, 0)[0] or KBackTab) and (_coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KUp, 0)[0] or KUp) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight)) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KUp, 0)[0] or KUp) and (_coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight)) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown) and (_coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight)) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) and _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight):  #396 (line in Coconut source)
                            _coconut.match_already_handled()  #396 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KChar, 1)[0] or KChar):  #396 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #396 (line in Coconut source)
                            _coconut_exhaustiveness_field_5 = _coconut.fields_of(KChar)(_coconut_exhaustiveness_field_3)[0]  #396 (line in Coconut source)
                            if _coconut_exhaustiveness_field_5 == "\t":  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #396 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                        _coconut.match_already_handled()  #396 (line in Coconut source)
                                    else:  #396 (line in Coconut source)
                                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                            else:  #396 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_5)  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KBackTab, 0)[0] or KBackTab):  #396 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #396 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #396 (line in Coconut source)
                                _coconut.match_already_handled()  #396 (line in Coconut source)
                            else:  #396 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KUp, 0)[0] or KUp):  #396 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #396 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                            else:  #396 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown):  #396 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #396 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                            else:  #396 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft):  #396 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #396 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                            else:  #396 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight):  #396 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #396 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                            else:  #396 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #396 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                    _coconut.match_already_handled()  #396 (line in Coconut source)
                                else:  #396 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                        else:  #396 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #396 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                                _coconut.match_already_handled()  #396 (line in Coconut source)
                            else:  #396 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                    else:  #396 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #396 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                            _coconut.match_already_handled()  #396 (line in Coconut source)
                        else:  #396 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                else:  #396 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #396 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #396 (line in Coconut source)
                        _coconut.match_already_handled()  #396 (line in Coconut source)
                    else:  #396 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #396 (line in Coconut source)
            else:  #396 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #396 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleFormEvent)  #386 (line in Coconut source)


_coconut_typevar_S_14 = _coconut.typing.TypeVar("_coconut_typevar_S_14", infer_variance=True)  #421 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #421 (line in Coconut source)
_coconut_typevar_N_28 = _coconut.typing.TypeVar("_coconut_typevar_N_28", infer_variance=True)  #421 (line in Coconut source)

@do  #421 (line in Coconut source)
async def _handle_field(event: BrickEvent[_coconut_typevar_N_28, _coconut_typevar_E_14], name: _coconut_typevar_N_28) -> EventM[_coconut_typevar_N_28, Form[_coconut_typevar_S_14, _coconut_typevar_E_14, _coconut_typevar_N_28], Unit]:  #422 (line in Coconut source)
    form: Form[_coconut_typevar_S_14, _coconut_typevar_E_14, _coconut_typevar_N_28] = await get  #423 (line in Coconut source)
    found = [  #424 (line in Coconut source)
        (n, made, f) for n, made in enumerate(form.formFieldStates) for f in made.formFields if f.formFieldName == name]  #425 (line in Coconut source)
    if not found:  #427 (line in Coconut source)
        return pure(())  #428 (line in Coconut source)
    n, made, f = found[0]  #429 (line in Coconut source)
    after = await nestEventM_(made.formFieldState, f.formFieldHandleEvent(event))  #430 (line in Coconut source)
    value = f.formFieldValidate(after)  #431 (line in Coconut source)
# (what isn't valid is only in the field)
    return put(form._replace(  #433 (line in Coconut source)
        formState=set(made.formFieldLens, value.x, form.formState) if (isinstance)(value, Just) else form.formState,  #434 (line in Coconut source)
        formFieldStates=(  #435 (line in Coconut source)
            *form.formFieldStates[:n], made._replace(formFieldState=after), *form.formFieldStates[n + 1:])))  #436 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle_field)  #421 (line in Coconut source)


__all__ = [  #441 (line in Coconut source)
    "FormField",  #442 (line in Coconut source)
    "FormFieldVisibilityMode",  #443 (line in Coconut source)
    "FormFieldState",  #444 (line in Coconut source)
    "Form",  #445 (line in Coconut source)
    "newForm",  #446 (line in Coconut source)
    "updateFormState",  #447 (line in Coconut source)
    "setFormFocus",  #448 (line in Coconut source)
    "setFormConcat",  #449 (line in Coconut source)
    "setFieldConcat",  #450 (line in Coconut source)
    "setFieldVisibilityMode",  #451 (line in Coconut source)
    "setFieldValid",  #452 (line in Coconut source)
    "invalidFields",  #453 (line in Coconut source)
    "allFieldsValid",  #454 (line in Coconut source)
    "formAttr",  #455 (line in Coconut source)
    "invalidFormInputAttr",  #456 (line in Coconut source)
    "focusedFormInputAttr",  #457 (line in Coconut source)
    "checkboxField",  #458 (line in Coconut source)
    "checkboxCustomField",  #459 (line in Coconut source)
    "radioField",  #460 (line in Coconut source)
    "radioCustomField",  #461 (line in Coconut source)
    "listField",  #462 (line in Coconut source)
    "editField",  #463 (line in Coconut source)
    "editTextField",  #464 (line in Coconut source)
    "editPasswordField",  #465 (line in Coconut source)
    "editShowableField",  #466 (line in Coconut source)
    "editShowableFieldWithValidate",  #467 (line in Coconut source)
    "renderForm",  #468 (line in Coconut source)
    "renderFormFieldState",  #469 (line in Coconut source)
    "handleFormEvent", "_coconut_op_U40_U40_U3d",  #470 (line in Coconut source)
    "ShowFocusedFieldOnly",  #472 (line in Coconut source)
    "ShowCompositeField",  #473 (line in Coconut source)
    "ShowAugmentedField"]  #474 (line in Coconut source)
