#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc82bb842

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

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
from prelude.Brick.Types.Common import Location  #28 (line in Coconut source)
from prelude.Brick.Types.EventM import EventM  #29 (line in Coconut source)
from prelude.Brick.Types.EventM import get  #29 (line in Coconut source)
from prelude.Brick.Types.EventM import modify  #29 (line in Coconut source)
from prelude.Brick.Types.EventM import nestEventM_  #29 (line in Coconut source)
from prelude.Brick.Types.EventM import put  #29 (line in Coconut source)
from prelude.Brick.Types.Internal import BrickEvent  #30 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseDown  #30 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseUp  #30 (line in Coconut source)
from prelude.Brick.Types.Internal import VtyEvent  #30 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #30 (line in Coconut source)
from prelude.Brick.Widgets.Core import clickable  #31 (line in Coconut source)
from prelude.Brick.Widgets.Core import forceAttr  #31 (line in Coconut source)
from prelude.Brick.Widgets.Core import putCursor  #31 (line in Coconut source)
from prelude.Brick.Widgets.Core import txt  #31 (line in Coconut source)
from prelude.Brick.Widgets.Core import vBox  #31 (line in Coconut source)
from prelude.Brick.Widgets.Core import visible  #31 (line in Coconut source)
from prelude.Brick.Widgets.Core import withDefAttr  #31 (line in Coconut source)
from prelude.Brick.Widgets.Edit import applyEdit  #40 (line in Coconut source)
from prelude.Brick.Widgets.Edit import editor  #40 (line in Coconut source)
from prelude.Brick.Widgets.Edit import getEditContents  #40 (line in Coconut source)
from prelude.Brick.Widgets.Edit import handleEditorEvent  #40 (line in Coconut source)
from prelude.Brick.Widgets.Edit import renderEditor  #40 (line in Coconut source)
from prelude.Brick.Widgets.List import List  #47 (line in Coconut source)
from prelude.Brick.Widgets.List import handleListEvent  #47 (line in Coconut source)
from prelude.Brick.Widgets.List import list_  #47 (line in Coconut source)
from prelude.Brick.Widgets.List import listMoveToElement  #47 (line in Coconut source)
from prelude.Brick.Widgets.List import listSelectedElement  #47 (line in Coconut source)
from prelude.Brick.Widgets.List import renderList  #47 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #50 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #51 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #52 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #53 (line in Coconut source)
from prelude.Data.Text.Zipper import clearZipper  #54 (line in Coconut source)
from prelude.Data.Text.Zipper import gotoEOF  #54 (line in Coconut source)
from prelude.Data.Text.Zipper import insertMany  #54 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  #55 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBackTab  #55 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #55 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDown  #55 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KLeft  #55 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KRight  #55 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUp  #55 (line in Coconut source)
from prelude.Text.Read import readMaybe  #64 (line in Coconut source)
from prelude.Text.Show import show  #65 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #70 (line in Coconut source)
if TYPE_CHECKING:  #70 (line in Coconut source)
    class _coconut_data_fields_FormField(_coconut.typing.Tuple['_coconut_typevar_N_0', '_coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]', 'bool', '_coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]', '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_E_0, _coconut_typevar_N_0]):  #70 (line in Coconut source)
        __match_args__ = ('formFieldName', 'formFieldValidate', 'formFieldExternallyValid', 'formFieldRender', 'formFieldHandleEvent')  #70 (line in Coconut source)
        def __new__(cls,  #70 (line in Coconut source)
            formFieldName: '_coconut_typevar_N_0',  #71 (line in Coconut source)
            formFieldValidate: '_coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]',  #72 (line in Coconut source)
            formFieldExternallyValid: 'bool',  #73 (line in Coconut source)
            formFieldRender: '_coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]',  #74 (line in Coconut source)
            formFieldHandleEvent: '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]'):  #75 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def formFieldName(self) -> '_coconut_typevar_N_0':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def formFieldValidate(self) -> '_coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def formFieldExternallyValid(self) -> 'bool':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def formFieldRender(self) -> '_coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def formFieldHandleEvent(self) -> '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    class _coconut_data_fields_FormField(_coconut.NamedTuple("FormField", [("formFieldName", '_coconut_typevar_N_0'), ("formFieldValidate", '_coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]'), ("formFieldExternallyValid", 'bool'), ("formFieldRender", '_coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]'), ("formFieldHandleEvent", '_coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_E_0, _coconut_typevar_N_0]):  #70 (line in Coconut source)
        __slots__ = ()  #70 (line in Coconut source)
class FormField(_coconut_data_fields_FormField[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_E_0, _coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_E_0, _coconut_typevar_N_0]):  #70 (line in Coconut source)
    """
    data FormField a b e n = FormField {formFieldName :: n, formFieldValidate :: b -> Maybe a,
        formFieldExternallyValid :: Bool, formFieldRender :: Bool -> b -> Widget n,
        formFieldHandleEvent :: BrickEvent n e -> EventM n b ()}
    -- a widget with the state b, that edits an a
    """  #82 (line in Coconut source)


    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('formFieldName', 'formFieldValidate', 'formFieldExternallyValid', 'formFieldRender', 'formFieldHandleEvent')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        formFieldName: _coconut_typevar_N_0  #70 (line in Coconut source)
        formFieldValidate: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[_coconut_typevar_A_0]]  #70 (line in Coconut source)
        formFieldExternallyValid: bool  #70 (line in Coconut source)
        formFieldRender: _coconut.typing.Callable[[bool, _coconut_typevar_B_0], Widget[_coconut_typevar_N_0]]  #70 (line in Coconut source)
        formFieldHandleEvent: _coconut.typing.Callable[[BrickEvent[_coconut_typevar_N_0, _coconut_typevar_E_0]], EventM[_coconut_typevar_N_0, _coconut_typevar_B_0, Unit]]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formFieldName, formFieldValidate, formFieldExternallyValid, formFieldRender, formFieldHandleEvent,) = _coconut.data_field_getters(5)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formFieldName', 'formFieldValidate', 'formFieldExternallyValid', 'formFieldRender', 'formFieldHandleEvent'))  #70 (line in Coconut source)

class _coconut_union_FormFieldVisibilityMode(_coconut.union_base):  #85 (line in Coconut source)
    """
    data FormFieldVisibilityMode = ShowFocusedFieldOnly | ShowCompositeField | ShowAugmentedField
    -- how much of what has the focus a viewport that it's in shows: just that,
    --  all of what edits the same part, or that with what @@= added
    """  #90 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ShowFocusedFieldOnly], _coconut.typing.Type[ShowCompositeField], _coconut.typing.Type[ShowAugmentedField]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormFieldVisibilityMode]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('ShowFocusedFieldOnly', 'ShowCompositeField', 'ShowAugmentedField')  #85 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FormFieldVisibilityMode = _coconut.class_named(_coconut_py_str('FormFieldVisibilityMode'))(_coconut_union_FormFieldVisibilityMode)  #85 (line in Coconut source)
class ShowFocusedFieldOnly(_coconut_union_FormFieldVisibilityMode, _coconut.collections.namedtuple("ShowFocusedFieldOnly", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class ShowCompositeField(_coconut_union_FormFieldVisibilityMode, _coconut.collections.namedtuple("ShowCompositeField", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class ShowAugmentedField(_coconut_union_FormFieldVisibilityMode, _coconut.collections.namedtuple("ShowAugmentedField", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)



if TYPE_CHECKING:  #85 (line in Coconut source)
    FormFieldVisibilityMode: _coconut.typing.TypeAlias = ShowFocusedFieldOnly | ShowCompositeField | ShowAugmentedField  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union_FormFieldVisibilityMode.__union_variants__ = (ShowFocusedFieldOnly, ShowCompositeField, ShowAugmentedField)  #85 (line in Coconut source)
    _coconut_union_FormFieldVisibilityMode.__union__ = _coconut_union_FormFieldVisibilityMode  #85 (line in Coconut source)
    FormFieldVisibilityMode = _coconut_union_FormFieldVisibilityMode  #85 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #96 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields_FormFieldState(_coconut.typing.Tuple['T.Any', 'Lens', '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', 'T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]', '_coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]', '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]', 'FormFieldVisibilityMode'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_1, _coconut_typevar_N_1]):  #96 (line in Coconut source)
        __match_args__ = ('formFieldState', 'formFieldLens', 'formFieldUpdate', 'formFields', 'formFieldRenderHelper', 'formFieldConcat', 'formFieldVisibilityMode')  #96 (line in Coconut source)
        def __new__(cls,  #96 (line in Coconut source)
            formFieldState: 'T.Any',  #97 (line in Coconut source)
            formFieldLens: 'Lens',  #98 (line in Coconut source)
            formFieldUpdate: '_coconut.typing.Callable[[T.Any, T.Any], T.Any]',  #99 (line in Coconut source)
            formFields: 'T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]',  #100 (line in Coconut source)
            formFieldRenderHelper: '_coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]',  #101 (line in Coconut source)
            formFieldConcat: '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]',  #102 (line in Coconut source)
            formFieldVisibilityMode: 'FormFieldVisibilityMode') -> 'FormFieldState[_coconut.typing.Any, _coconut_typevar_E_1, _coconut_typevar_N_1]':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def formFieldState(self) -> 'T.Any':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def formFieldLens(self) -> 'Lens':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def formFieldUpdate(self) -> '_coconut.typing.Callable[[T.Any, T.Any], T.Any]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def formFields(self) -> 'T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def formFieldRenderHelper(self) -> '_coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def formFieldConcat(self) -> '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def formFieldVisibilityMode(self) -> 'FormFieldVisibilityMode':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields_FormFieldState(_coconut.NamedTuple("FormFieldState", [("formFieldState", 'T.Any'), ("formFieldLens", 'Lens'), ("formFieldUpdate", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("formFields", 'T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]'), ("formFieldRenderHelper", '_coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]'), ("formFieldConcat", '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]'), ("formFieldVisibilityMode", 'FormFieldVisibilityMode')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_1, _coconut_typevar_N_1]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class FormFieldState(_coconut_data_fields_FormFieldState[_coconut_typevar_S_0, _coconut_typevar_E_1, _coconut_typevar_N_1], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_E_1, _coconut_typevar_N_1]):  #96 (line in Coconut source)
    """data FormFieldState s e n -- the fields that edit one part of an s together"""  #105 (line in Coconut source)


    #: a field, from the whole form's first value
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('formFieldState', 'formFieldLens', 'formFieldUpdate', 'formFields', 'formFieldRenderHelper', 'formFieldConcat', 'formFieldVisibilityMode')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        formFieldState: T.Any  #96 (line in Coconut source)
        formFieldLens: Lens  #96 (line in Coconut source)
        formFieldUpdate: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #96 (line in Coconut source)
        formFields: T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...]  #96 (line in Coconut source)
        formFieldRenderHelper: _coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]  #96 (line in Coconut source)
        formFieldConcat: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]  #96 (line in Coconut source)
        formFieldVisibilityMode: FormFieldVisibilityMode  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formFieldState, formFieldLens, formFieldUpdate, formFields, formFieldRenderHelper, formFieldConcat, formFieldVisibilityMode,) = _coconut.data_field_getters(7)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    def __new__(cls,  #96 (line in Coconut source)
        formFieldState: T.Any,  #97 (line in Coconut source)
        formFieldLens: Lens,  #98 (line in Coconut source)
        formFieldUpdate: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #99 (line in Coconut source)
        formFields: T.Tuple[FormField[T.Any, T.Any, _coconut_typevar_E_1, _coconut_typevar_N_1], ...],  #100 (line in Coconut source)
        formFieldRenderHelper: _coconut.typing.Callable[[Widget[_coconut_typevar_N_1]], Widget[_coconut_typevar_N_1]]=ident,  #101 (line in Coconut source)
        formFieldConcat: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_1]]], Widget[_coconut_typevar_N_1]]=vBox,  #102 (line in Coconut source)
        formFieldVisibilityMode: FormFieldVisibilityMode=ShowFocusedFieldOnly()) -> 'FormFieldState[_coconut.typing.Any, _coconut_typevar_E_1, _coconut_typevar_N_1]':  #103 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (formFieldState, formFieldLens, formFieldUpdate, formFields, formFieldRenderHelper, formFieldConcat, formFieldVisibilityMode))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2]}  #96 (line in Coconut source)
        _field_defaults = {"formFieldRenderHelper": __new__.__defaults__[0], "formFieldConcat": __new__.__defaults__[1], "formFieldVisibilityMode": __new__.__defaults__[2]}  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formFieldState', 'formFieldLens', 'formFieldUpdate', 'formFields', 'formFieldRenderHelper', 'formFieldConcat', 'formFieldVisibilityMode'))  #96 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #109 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    _MakeField = _coconut.TypeAliasType("_MakeField", '_coconut.typing.Callable[[_coconut_typevar_S_1], FormFieldState[_coconut_typevar_S_1, _coconut_typevar_E_2, _coconut_typevar_N_2]]', type_params=(_coconut_typevar_S_1, _coconut_typevar_E_2, _coconut_typevar_N_2,))  # type: _coconut.typing.TypeAlias  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    _MakeField = _coconut_type_alias('_MakeField', '_coconut.typing.Callable[[_coconut_typevar_S_1], FormFieldState[_coconut_typevar_S_1, _coconut_typevar_E_2, _coconut_typevar_N_2]]', _coconut.globals(), None, None, (_coconut_typevar_S_1, _coconut_typevar_E_2, _coconut_typevar_N_2,))  #109 (line in Coconut source)



_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #112 (line in Coconut source)
if TYPE_CHECKING:  #112 (line in Coconut source)
    class _coconut_data_fields_Form(_coconut.typing.Tuple['_coconut_typevar_S_2', 'FocusRing[_coconut_typevar_N_3]', 'T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]', '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3]):  #112 (line in Coconut source)
        __match_args__ = ('formState', 'formFocus', 'formFieldStates', 'formConcatAll')  #112 (line in Coconut source)
        def __new__(cls,  #112 (line in Coconut source)
            formState: '_coconut_typevar_S_2',  #113 (line in Coconut source)
            formFocus: 'FocusRing[_coconut_typevar_N_3]',  #114 (line in Coconut source)
            formFieldStates: 'T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]',  #115 (line in Coconut source)
            formConcatAll: '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]'):  #116 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #112 (line in Coconut source)
        @_coconut.property  #112 (line in Coconut source)
        def formState(self) -> '_coconut_typevar_S_2':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
        @_coconut.property  #112 (line in Coconut source)
        def formFocus(self) -> 'FocusRing[_coconut_typevar_N_3]':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
        @_coconut.property  #112 (line in Coconut source)
        def formFieldStates(self) -> 'T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
        @_coconut.property  #112 (line in Coconut source)
        def formConcatAll(self) -> '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    class _coconut_data_fields_Form(_coconut.NamedTuple("Form", [("formState", '_coconut_typevar_S_2'), ("formFocus", 'FocusRing[_coconut_typevar_N_3]'), ("formFieldStates", 'T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]'), ("formConcatAll", '_coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]')]), _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3]):  #112 (line in Coconut source)
        __slots__ = ()  #112 (line in Coconut source)
class Form(_coconut_data_fields_Form[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3]):  #112 (line in Coconut source)
    """data Form s e n = Form {formFocus :: FocusRing n, formState :: s, …}"""  #118 (line in Coconut source)


    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('formState', 'formFocus', 'formFieldStates', 'formConcatAll')  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        formState: _coconut_typevar_S_2  #112 (line in Coconut source)
        formFocus: FocusRing[_coconut_typevar_N_3]  #112 (line in Coconut source)
        formFieldStates: T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...]  #112 (line in Coconut source)
        formConcatAll: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formState, formFocus, formFieldStates, formConcatAll,) = _coconut.data_field_getters(4)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    def __new__(cls,  #112 (line in Coconut source)
        formState: _coconut_typevar_S_2,  #113 (line in Coconut source)
        formFocus: FocusRing[_coconut_typevar_N_3],  #114 (line in Coconut source)
        formFieldStates: T.Tuple[FormFieldState[_coconut_typevar_S_2, _coconut_typevar_E_3, _coconut_typevar_N_3], ...],  #115 (line in Coconut source)
        formConcatAll: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_3]]], Widget[_coconut_typevar_N_3]]=vBox):  #116 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (formState, formFocus, formFieldStates, formConcatAll))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #112 (line in Coconut source)
        _field_defaults = {"formConcatAll": __new__.__defaults__[0]}  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formState', 'formFocus', 'formFieldStates', 'formConcatAll'))  #112 (line in Coconut source)

_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #121 (line in Coconut source)

def newForm(fields: _coconut.typing.Iterable[_MakeField[_coconut_typevar_S_3, _coconut_typevar_E_4, _coconut_typevar_N_4]], state: _coconut_typevar_S_3) -> Form[_coconut_typevar_S_3, _coconut_typevar_E_4, _coconut_typevar_N_4]:  #121 (line in Coconut source)
    """newForm :: [s -> FormFieldState s e n] -> s -> Form s e n"""  #122 (line in Coconut source)
    _coconut_where_states_0 = tuple((make(state) for make in fields))  #126 (line in Coconut source)


    return Form(  #123 (line in Coconut source)
        state, focusRing([name for made in _coconut_where_states_0 for name in _names(made)]), _coconut_where_states_0)  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newForm)  #121 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #129 (line in Coconut source)

def _names(made: FormFieldState[T.Any, T.Any, _coconut_typevar_N_5]) -> T.List[_coconut_typevar_N_5]:  #129 (line in Coconut source)
    return [f.formFieldName for f in made.formFields]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #129 (line in Coconut source)


def _coconut_op_U40_U40_U3d(helper: _coconut.typing.Callable[[Widget[T.Any]], Widget[T.Any]],  #135 (line in Coconut source)
    make: _MakeField[T.Any, T.Any, T.Any]) -> _MakeField[T.Any, T.Any, T.Any]:  #136 (line in Coconut source)
    """
    (@@=) :: (Widget n -> Widget n) -> (s -> FormFieldState s e n) -> s -> FormFieldState s e n
    -- adds something to a field, such as a label
    """  #140 (line in Coconut source)
    return _coconut_base_compose(make,  #141 (line in Coconut source)
        ((lambda made: made._replace(  #142 (line in Coconut source)
            formFieldRenderHelper=_coconut_base_compose(made.formFieldRenderHelper, (helper, 0, False)))), 0, False))  #143 (line in Coconut source)


# Changing a form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U40_U3d)  #134 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def updateFormState(state: _coconut_typevar_S_4, form: Form[_coconut_typevar_S_4, _coconut_typevar_E_5, _coconut_typevar_N_6]) -> Form[_coconut_typevar_S_4, _coconut_typevar_E_5, _coconut_typevar_N_6]:  #151 (line in Coconut source)
    """updateFormState :: s -> Form s e n -> Form s e n -- the value, and what's shown of it"""  #152 (line in Coconut source)
    return _coconut_tail_call_of(form._replace)(formState=state, formFieldStates=tuple(  #153 (line in Coconut source)
        (made._replace(  #154 (line in Coconut source)
            formFieldState=made.formFieldUpdate(  #155 (line in Coconut source)
                view(made.formFieldLens, state), made.formFieldState))  #156 (line in Coconut source)
        for made in form.formFieldStates)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateFormState)  #151 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #163 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #163 (line in Coconut source)
_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def setFormFocus(name: _coconut_typevar_N_7, form: Form[_coconut_typevar_S_5, _coconut_typevar_E_6, _coconut_typevar_N_7]) -> Form[_coconut_typevar_S_5, _coconut_typevar_E_6, _coconut_typevar_N_7]:  #163 (line in Coconut source)
    """setFormFocus :: Eq n => n -> Form s e n -> Form s e n"""  #164 (line in Coconut source)
    return _coconut_tail_call_of(_refocused)(_coconut_partial(focusSetCurrent, name), form)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFormFocus)  #163 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def _refocused(  #168 (line in Coconut source)
    func: _coconut.typing.Callable[[FocusRing[_coconut_typevar_N_8]], FocusRing[_coconut_typevar_N_8]],  #169 (line in Coconut source)
    form: Form[_coconut_typevar_S_6, _coconut_typevar_E_7, _coconut_typevar_N_8]  #170 (line in Coconut source)
    ) -> Form[_coconut_typevar_S_6, _coconut_typevar_E_7, _coconut_typevar_N_8]:  #171 (line in Coconut source)
    return _coconut_tail_call_of(form._replace)(formFocus=func(form.formFocus))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refocused)  #168 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def setFormConcat(  #175 (line in Coconut source)
    join: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_9]]], Widget[_coconut_typevar_N_9]],  #176 (line in Coconut source)
    form: Form[_coconut_typevar_S_7, _coconut_typevar_E_8, _coconut_typevar_N_9]  #177 (line in Coconut source)
    ) -> Form[_coconut_typevar_S_7, _coconut_typevar_E_8, _coconut_typevar_N_9]:  #178 (line in Coconut source)
    """setFormConcat :: ([Widget n] -> Widget n) -> Form s e n -> Form s e n -- how its fields are put together"""  #179 (line in Coconut source)
    return _coconut_tail_call_of(form._replace)(formConcatAll=join)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFormConcat)  #175 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def setFieldConcat(  #183 (line in Coconut source)
    join: _coconut.typing.Callable[[_coconut.typing.Iterable[Widget[_coconut_typevar_N_10]]], Widget[_coconut_typevar_N_10]],  #184 (line in Coconut source)
    made: FormFieldState[_coconut_typevar_S_8, _coconut_typevar_E_9, _coconut_typevar_N_10]  #185 (line in Coconut source)
    ) -> FormFieldState[_coconut_typevar_S_8, _coconut_typevar_E_9, _coconut_typevar_N_10]:  #186 (line in Coconut source)
    """setFieldConcat :: ([Widget n] -> Widget n) -> FormFieldState s e n -> FormFieldState s e n"""  #187 (line in Coconut source)
    return _coconut_tail_call_of(made._replace)(formFieldConcat=join)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFieldConcat)  #183 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def _change_field(  #191 (line in Coconut source)
    name: _coconut_typevar_N_11,  #192 (line in Coconut source)
    func: _coconut.typing.Callable[[FormFieldState[_coconut_typevar_S_9, _coconut_typevar_E_10, _coconut_typevar_N_11]], FormFieldState[_coconut_typevar_S_9, _coconut_typevar_E_10, _coconut_typevar_N_11]],  #193 (line in Coconut source)
    form: Form[_coconut_typevar_S_9, _coconut_typevar_E_10, _coconut_typevar_N_11]  #194 (line in Coconut source)
    ) -> Form[_coconut_typevar_S_9, _coconut_typevar_E_10, _coconut_typevar_N_11]:  #195 (line in Coconut source)
    return _coconut_tail_call_of(form._replace)(formFieldStates=tuple(  #196 (line in Coconut source)
        (func(made) if name in _names(made) else made for made in form.formFieldStates)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_field)  #191 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def setFieldVisibilityMode(  #201 (line in Coconut source)
    name: _coconut_typevar_N_12,  #202 (line in Coconut source)
    mode: FormFieldVisibilityMode,  #203 (line in Coconut source)
    form: Form[_coconut_typevar_S_10, _coconut_typevar_E_11, _coconut_typevar_N_12]  #204 (line in Coconut source)
    ) -> Form[_coconut_typevar_S_10, _coconut_typevar_E_11, _coconut_typevar_N_12]:  #205 (line in Coconut source)
    """setFieldVisibilityMode :: Eq n => n -> FormFieldVisibilityMode -> Form s e n -> Form s e n"""  #206 (line in Coconut source)
    return _coconut_tail_call_of(_change_field)(name, _coconut.operator.methodcaller("_replace", formFieldVisibilityMode=mode), form)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFieldVisibilityMode)  #201 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def setFieldValid(valid: bool, name: _coconut_typevar_N_13, form: Form[_coconut_typevar_S_11, _coconut_typevar_E_12, _coconut_typevar_N_13]) -> Form[_coconut_typevar_S_11, _coconut_typevar_E_12, _coconut_typevar_N_13]:  #210 (line in Coconut source)
    """
    setFieldValid :: Eq n => Bool -> n -> Form s e n -> Form s e n
    -- for what a field can't check itself, such as if it agrees with another
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(_change_field)(name, lambda made: made._replace(formFields=tuple(  #215 (line in Coconut source)
        (f._replace(formFieldExternallyValid=valid) if f.formFieldName == name else f  #216 (line in Coconut source)
        for f in made.formFields)))  #217 (line in Coconut source)
        , form)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFieldValid)  #210 (line in Coconut source)


def _is_valid(f: FormField[T.Any, T.Any, T.Any, T.Any], state: T.Any) -> bool:  #221 (line in Coconut source)
    return f.formFieldExternallyValid and (isinstance)(f.formFieldValidate(state), Just)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_valid)  #221 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #225 (line in Coconut source)

def invalidFields(form: Form[T.Any, T.Any, _coconut_typevar_N_14]) -> T.List[_coconut_typevar_N_14]:  #225 (line in Coconut source)
    """invalidFields :: Form s e n -> [n]"""  #226 (line in Coconut source)
    return [  #227 (line in Coconut source)
        f.formFieldName  #228 (line in Coconut source)
        for made in form.formFieldStates  #229 (line in Coconut source)
        for f in made.formFields  #230 (line in Coconut source)
        if not _is_valid(f, made.formFieldState)]  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invalidFields)  #225 (line in Coconut source)


def allFieldsValid(form: Form[T.Any, T.Any, T.Any]) -> bool:  #235 (line in Coconut source)
    """allFieldsValid :: Form s e n -> Bool"""  #236 (line in Coconut source)
    return not invalidFields(form)  #237 (line in Coconut source)


# Kinds of fields:

#: formAttr, invalidFormInputAttr, focusedFormInputAttr :: AttrName
if not TYPE_CHECKING: _coconut_lazy_annotate_def(allFieldsValid)  #235 (line in Coconut source)


formAttr = attrName("brickForm")  #243 (line in Coconut source)
invalidFormInputAttr = formAttr + attrName("invalidInput")  #244 (line in Coconut source)
focusedFormInputAttr = formAttr + attrName("focusedInput")  #245 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _option(  #248 (line in Coconut source)
    marks: str,  #249 (line in Coconut source)
    chosen: bool,  #250 (line in Coconut source)
    label: str,  #251 (line in Coconut source)
    name: T.Any,  #252 (line in Coconut source)
    focused: bool  #253 (line in Coconut source)
    ) -> Widget[T.Any]:  #254 (line in Coconut source)
    """Such as [X] for True; the marks are its three characters."""  #255 (line in Coconut source)
    shown = txt(f"{marks[0]}{marks[1] if chosen else ' '}{marks[2]} {label}")  #256 (line in Coconut source)
    return _coconut_tail_call_of(clickable)(name, withDefAttr(  #257 (line in Coconut source)
        focusedFormInputAttr, putCursor(name, Location(1, 0), shown)  #258 (line in Coconut source)
        ) if focused else shown)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #248 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def _on_choice(  #262 (line in Coconut source)
    name: T.Any,  #263 (line in Coconut source)
    action: EventM[T.Any, _coconut_typevar_A_1, Unit],  #264 (line in Coconut source)
    event: BrickEvent[T.Any, T.Any]  #265 (line in Coconut source)
    ) -> EventM[T.Any, _coconut_typevar_A_1, Unit]:  #266 (line in Coconut source)
    """If it's clicked, or space is pressed."""  #267 (line in Coconut source)
    _coconut_case_match_to_0 = event  #268 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #269 (line in Coconut source)
    if TYPE_CHECKING:  #269 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #269 (line in Coconut source)
        _coconut_match_set_name_clicked = _coconut.unmatched  #269 (line in Coconut source)
        clicked = _coconut.unmatched  #269 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, MouseDown if TYPE_CHECKING or _coconut_type(MouseDown) is _coconut_type else _coconut_checkable(MouseDown)):  #269 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, MouseDown, 'MouseDown', 4)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #269 (line in Coconut source)
            _coconut_match_set_name_clicked = _coconut_match_temp_0[0]  #269 (line in Coconut source)
            _coconut_case_match_check_0 = True  #269 (line in Coconut source)
    if _coconut_case_match_check_0:  #269 (line in Coconut source)
        clicked = _coconut_match_set_name_clicked  #269 (line in Coconut source)
    if _coconut_case_match_check_0 and not (clicked == name):  #269 (line in Coconut source)
        _coconut_case_match_check_0 = False  #269 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            assert clicked == name  #269 (line in Coconut source)
        return action  #269 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #270 (line in Coconut source)
        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #270 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, VtyEvent if TYPE_CHECKING or _coconut_type(VtyEvent) is _coconut_type else _coconut_checkable(VtyEvent)):  #270 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #270 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey)):  #270 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #270 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #270 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3[1]  #270 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_4, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar))) and ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #270 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                            if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == " "):  #270 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #270 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #270 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case VtyEvent(EvKey(KChar(" "), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #270 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #270 (line in Coconut source)
            return action  #270 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_choice)  #262 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def checkboxField(part: Lens, name: _coconut_typevar_N_15, label: str) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_15]:  #274 (line in Coconut source)
    """checkboxField :: (Ord n, Show n) => Lens' s Bool -> n -> Text -> s -> FormFieldState s e n"""  #275 (line in Coconut source)
    return _coconut_tail_call_of(checkboxCustomField)("[", "X", "]", part, name, label)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkboxField)  #274 (line in Coconut source)


_coconut_typevar_N_16 = _coconut.typing.TypeVar("_coconut_typevar_N_16", infer_variance=True)  #279 (line in Coconut source)

def checkboxCustomField(  #279 (line in Coconut source)
    left: str,  #280 (line in Coconut source)
    check: str,  #281 (line in Coconut source)
    right: str,  #282 (line in Coconut source)
    part: Lens,  #283 (line in Coconut source)
    name: _coconut_typevar_N_16,  #284 (line in Coconut source)
    label: str  #285 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_16]:  #286 (line in Coconut source)
    """
    checkboxCustomField :: (Ord n, Show n) =>
        Char -> Char -> Char -> Lens' s Bool -> n -> Text -> s -> FormFieldState s e n
    """  #290 (line in Coconut source)
    return lambda state: FormFieldState(view(part, state), part, lambda new, _: new, (FormField(  #291 (line in Coconut source)
        name,  #292 (line in Coconut source)
        Just,  #293 (line in Coconut source)
        True,  #294 (line in Coconut source)
        lambda focused, on: _option(left + check + right, on, label, name, focused),  #295 (line in Coconut source)
        _coconut_partial(_on_choice, name, modify((_coconut.operator.not_)))),))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkboxCustomField)  #279 (line in Coconut source)


_coconut_typevar_N_17 = _coconut.typing.TypeVar("_coconut_typevar_N_17", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def radioField(  #300 (line in Coconut source)
    part: Lens,  #301 (line in Coconut source)
    options: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut_typevar_N_17, str])]  #302 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_17]:  #303 (line in Coconut source)
    """
    radioField :: (Ord n, Show n, Eq a) => Lens' s a -> [(a, n, Text)] -> s -> FormFieldState s e n
    -- each value, with a name and a label
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(radioCustomField)("[", "*", "]", part, options)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radioField)  #300 (line in Coconut source)


_coconut_typevar_N_18 = _coconut.typing.TypeVar("_coconut_typevar_N_18", infer_variance=True)  #311 (line in Coconut source)

def radioCustomField(  #311 (line in Coconut source)
    left: str,  #312 (line in Coconut source)
    check: str,  #313 (line in Coconut source)
    right: str,  #314 (line in Coconut source)
    part: Lens,  #315 (line in Coconut source)
    options: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut_typevar_N_18, str])]  #316 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_18]:  #317 (line in Coconut source)
    """
    radioCustomField :: (Ord n, Show n, Eq a) =>
        Char -> Char -> Char -> Lens' s a -> [(a, n, Text)] -> s -> FormFieldState s e n
    """  #321 (line in Coconut source)

    def option(  #323 (line in Coconut source)
        value: T.Any,  #324 (line in Coconut source)
        name: _coconut_typevar_N_18,  #325 (line in Coconut source)
        label: str  #326 (line in Coconut source)
        ) -> FormField[T.Any, T.Any, T.Any, _coconut_typevar_N_18]:  #327 (line in Coconut source)
        return FormField(  #327 (line in Coconut source)
            name,  #328 (line in Coconut source)
            Just,  #329 (line in Coconut source)
            True,  #330 (line in Coconut source)
            lambda focused, now: _option(  #331 (line in Coconut source)
                left + check + right, now == value, label, name, focused),  #332 (line in Coconut source)
            _coconut_partial(_on_choice, name, put(value)))  #334 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(option, None,  #323 (line in Coconut source)
        lambda: {"T": lambda: T,  #324 (line in Coconut source)
        "_coconut_typevar_N_18": lambda: _coconut_typevar_N_18, "str": lambda: str,  #326 (line in Coconut source)
        "FormField": lambda: FormField})  #327 (line in Coconut source)


    fields = tuple((option(*entry) for entry in options))  #337 (line in Coconut source)
    return lambda state: FormFieldState(view(part, state), part, lambda new, _: new, fields)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radioCustomField)  #311 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #341 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #341 (line in Coconut source)
_coconut_typevar_N_19 = _coconut.typing.TypeVar("_coconut_typevar_N_19", infer_variance=True)  #341 (line in Coconut source)

def listField(  #341 (line in Coconut source)
    options: _coconut.typing.Callable[[_coconut_typevar_S_12], _coconut.typing.Iterable[_coconut_typevar_A_2]],  #342 (line in Coconut source)
    part: Lens,  #343 (line in Coconut source)
    draw: _coconut.typing.Callable[[bool, _coconut_typevar_A_2], Widget[_coconut_typevar_N_19]],  #344 (line in Coconut source)
    item_height: int,  #345 (line in Coconut source)
    name:  #346 (line in Coconut source)
    _coconut_typevar_N_19) -> _MakeField[_coconut_typevar_S_12, T.Any, _coconut_typevar_N_19]:  #347 (line in Coconut source)
    """
    listField :: (Ord n, Show n, Eq a) =>
        (s -> Vector a) -> Lens' s (Maybe a) -> (Bool -> a -> Widget n) -> Int -> n -> s -> FormFieldState s e n
    """  #351 (line in Coconut source)

    @_coconut_tco  #353 (line in Coconut source)
    def selecting(chosen: Maybe[_coconut_typevar_A_2], entries: List[_coconut_typevar_N_19, _coconut_typevar_A_2]) -> List[_coconut_typevar_N_19, _coconut_typevar_A_2]:  #353 (line in Coconut source)
        if (isinstance)(chosen, Just):  #354 (line in Coconut source)
            return _coconut_tail_call_of(listMoveToElement)(chosen.x, entries)  #354 (line in Coconut source)
        return entries  #354 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(selecting, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2, "List": lambda: List, "_coconut_typevar_N_19": lambda: _coconut_typevar_N_19})  #353 (line in Coconut source)


    @_coconut_tco  #356 (line in Coconut source)
    def selected(entries: List[_coconut_typevar_N_19, _coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #358 (line in Coconut source)
        else:  #356 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #356 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)
                if TYPE_CHECKING:  #356 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #356 (line in Coconut source)
                    x = _coconut.unmatched  #358 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #356 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, x))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #356 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #356 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, x))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7[1]  #356 (line in Coconut source)
                if _coconut_match_kwargs:  #356 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, x))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
                x = _coconut_match_set_name_x  #356 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #356 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #356 (line in Coconut source)
                return x  #358 (line in Coconut source)

        return _coconut_tail_call_of(listSelectedElement(  #356 (line in Coconut source)
            entries  #357 (line in Coconut source)
            ).__fmap__)((((lambda _coconut_lambda_arg_0: ([(x) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #358 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(selected, None, lambda: {"List": lambda: List, "_coconut_typevar_N_19": lambda: _coconut_typevar_N_19, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2, "Maybe": lambda: Maybe})  #356 (line in Coconut source)


    def make(state: _coconut_typevar_S_12) -> FormFieldState[_coconut_typevar_S_12, T.Any, _coconut_typevar_N_19]:  #360 (line in Coconut source)
        everything = list_(name, options(state), item_height)  #361 (line in Coconut source)
        of_state = lens(  #362 (line in Coconut source)
            lambda now: selecting(view(part, now), everything),  #363 (line in Coconut source)
            lambda now, entries: set(part, selected(entries), now))  #364 (line in Coconut source)
        return FormFieldState(  #366 (line in Coconut source)
            view(of_state, state), of_state, lambda new, old: selecting(selected(new), old), (FormField(  #367 (line in Coconut source)
                name,  #368 (line in Coconut source)
                Just,  #369 (line in Coconut source)
                True,  #370 (line in Coconut source)
                lambda focused, entries: renderList(draw, focused, entries),  #371 (line in Coconut source)
                lambda event: handleListEvent(  #372 (line in Coconut source)
                    event.event  #373 (line in Coconut source)
                ) if (isinstance)(event, VtyEvent) else pure(())),))  #374 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(make, None, lambda: {"_coconut_typevar_S_12": lambda: _coconut_typevar_S_12, "FormFieldState": lambda: FormFieldState, "T": lambda: T, "_coconut_typevar_N_19": lambda: _coconut_typevar_N_19})  #360 (line in Coconut source)


    return make  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listField)  #341 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_N_20 = _coconut.typing.TypeVar("_coconut_typevar_N_20", infer_variance=True)  #381 (line in Coconut source)

def editField(  #381 (line in Coconut source)
    part: Lens,  #382 (line in Coconut source)
    name: _coconut_typevar_N_20,  #383 (line in Coconut source)
    limit: Maybe[int],  #384 (line in Coconut source)
    shown: _coconut.typing.Callable[[_coconut_typevar_A_3], str],  #385 (line in Coconut source)
    parse: _coconut.typing.Callable[[T.List[str]], Maybe[_coconut_typevar_A_3]],  #386 (line in Coconut source)
    draw: _coconut.typing.Callable[[T.List[str]], Widget[_coconut_typevar_N_20]],  #387 (line in Coconut source)
    around: _coconut.typing.Callable[[Widget[_coconut_typevar_N_20]], Widget[_coconut_typevar_N_20]]  #388 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_20]:  #389 (line in Coconut source)
    """
    editField :: (Ord n, Show n) => Lens' s a -> n -> Maybe Int -> (a -> Text) -> ([Text] -> Maybe a) ->
        ([Text] -> Widget n) -> (Widget n -> Widget n) -> s -> FormFieldState s e n
    -- edits text: with how many lines there can be, the text of a value, the
    --  value of the text's lines, how to draw them, and what to put around that
    """  #395 (line in Coconut source)

    @_coconut_tco  #397 (line in Coconut source)
    def updated(new: _coconut_typevar_A_3, e: T.Any) -> T.Any:  #397 (line in Coconut source)
        _coconut_where_text_0 = shown(new)  #402 (line in Coconut source)

        if _coconut_where_text_0 == "\n".join(getEditContents(e)):  #399 (line in Coconut source)
            return e  #399 (line in Coconut source)
        return _coconut_tail_call_of(applyEdit)(_coconut_base_compose(clearZipper, (_coconut_partial(insertMany, _coconut_where_text_0), 0, False)), e)  #400 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(updated, None, lambda: {"_coconut_typevar_A_3": lambda: _coconut_typevar_A_3, "T": lambda: T})  #397 (line in Coconut source)


    return lambda state: FormFieldState(  #404 (line in Coconut source)
        applyEdit(gotoEOF, editor(name, limit, shown(view(part, state)))), part, updated, (FormField(  #405 (line in Coconut source)
            name,  #406 (line in Coconut source)
            _coconut_base_compose(getEditContents, (parse, 0, False)), True,  #407 (line in Coconut source)
            lambda focused, e: around(renderEditor(draw, focused, e)),  #409 (line in Coconut source)
            handleEditorEvent),))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editField)  #381 (line in Coconut source)


_joined = "\n".join  #415 (line in Coconut source)


_coconut_typevar_N_21 = _coconut.typing.TypeVar("_coconut_typevar_N_21", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #423 (line in Coconut source)
def editTextField(  #418 (line in Coconut source)
    part: Lens,  #419 (line in Coconut source)
    name: _coconut_typevar_N_21,  #420 (line in Coconut source)
    limit: Maybe[int]  #421 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_21]:  #422 (line in Coconut source)
    """editTextField :: (Ord n, Show n) => Lens' s Text -> n -> Maybe Int -> s -> FormFieldState s e n"""  #423 (line in Coconut source)
    return _coconut_tail_call_of(editField)(part, name, limit, ident, _coconut_base_compose(_joined, (Just, 0, False)), _coconut_base_compose(_joined, (txt, 0, False)), ident)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editTextField)  #418 (line in Coconut source)


_coconut_typevar_N_22 = _coconut.typing.TypeVar("_coconut_typevar_N_22", infer_variance=True)  #427 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def editPasswordField(part: Lens, name: _coconut_typevar_N_22) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_22]:  #427 (line in Coconut source)
    """editPasswordField :: (Ord n, Show n) => Lens' s Text -> n -> s -> FormFieldState s e n -- shown as asterisks"""  #428 (line in Coconut source)
    return _coconut_tail_call_of(editField)(  #429 (line in Coconut source)
        part,  #430 (line in Coconut source)
        name,  #431 (line in Coconut source)
        Just(1),  #432 (line in Coconut source)
        ident,  #433 (line in Coconut source)
        _coconut_base_compose("".join, (Just, 0, False)),  #434 (line in Coconut source)
        lambda lines: txt("*" * len("".join(lines))),  #435 (line in Coconut source)
        ident)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editPasswordField)  #427 (line in Coconut source)


_coconut_typevar_N_23 = _coconut.typing.TypeVar("_coconut_typevar_N_23", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #448 (line in Coconut source)
def editShowableField(  #440 (line in Coconut source)
    part: Lens,  #441 (line in Coconut source)
    name: _coconut_typevar_N_23,  #442 (line in Coconut source)
    typ: T.Any  #443 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_23]:  #444 (line in Coconut source)
    """
    editShowableField :: (Ord n, Show n, Read a, Show a) => Lens' s a -> n -> s -> FormFieldState s e n
    -- of this type, as show and read have it
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(editShowableFieldWithValidate)(part, name, typ, const(True))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editShowableField)  #440 (line in Coconut source)


_coconut_typevar_N_24 = _coconut.typing.TypeVar("_coconut_typevar_N_24", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #461 (line in Coconut source)
def editShowableFieldWithValidate(  #452 (line in Coconut source)
    part: Lens,  #453 (line in Coconut source)
    name: _coconut_typevar_N_24,  #454 (line in Coconut source)
    typ: T.Any,  #455 (line in Coconut source)
    valid: _coconut.typing.Callable[[T.Any], bool]  #456 (line in Coconut source)
    ) -> _MakeField[T.Any, T.Any, _coconut_typevar_N_24]:  #457 (line in Coconut source)
    """
    editShowableFieldWithValidate :: (Ord n, Show n, Read a, Show a) =>
        Lens' s a -> n -> (a -> Bool) -> s -> FormFieldState s e n
    """  #461 (line in Coconut source)

    @_coconut_tco  #463 (line in Coconut source)
    def parse(lines: T.List[str]) -> Maybe[T.Any]:  #463 (line in Coconut source)
        return _coconut_tail_call_of(readMaybe(_joined(lines), typ).__bind__)(lambda x: Just(x) if valid(x) else nothing)  #464 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "str": lambda: str, "Maybe": lambda: Maybe})  #463 (line in Coconut source)


    return _coconut_tail_call_of(editField)(part, name, Just(1), show, parse, _coconut_base_compose(_joined, (txt, 0, False)), ident)  #466 (line in Coconut source)


# Drawing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(editShowableFieldWithValidate)  #452 (line in Coconut source)


_coconut_typevar_N_25 = _coconut.typing.TypeVar("_coconut_typevar_N_25", infer_variance=True)  #472 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def renderForm(form: Form[T.Any, T.Any, _coconut_typevar_N_25]) -> Widget[_coconut_typevar_N_25]:  #472 (line in Coconut source)
    """renderForm :: Eq n => Form s e n -> Widget n"""  #473 (line in Coconut source)
    return _coconut_tail_call_of(form.formConcatAll)(  #474 (line in Coconut source)
        [renderFormFieldState(form.formFocus, made) for made in form.formFieldStates])  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderForm)  #472 (line in Coconut source)


_coconut_typevar_N_26 = _coconut.typing.TypeVar("_coconut_typevar_N_26", infer_variance=True)  #479 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def renderFormFieldState(  #479 (line in Coconut source)
    ring: FocusRing[_coconut_typevar_N_26],  #480 (line in Coconut source)
    made: FormFieldState[T.Any, T.Any, _coconut_typevar_N_26]  #481 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_26]:  #482 (line in Coconut source)
    """renderFormFieldState :: Eq n => FocusRing n -> FormFieldState s e n -> Widget n"""  #483 (line in Coconut source)
    current = focusGetCurrent(ring)  #484 (line in Coconut source)
    mode = made.formFieldVisibilityMode  #485 (line in Coconut source)
    has_focus = any((current == Just(name) for name in _names(made)))  #486 (line in Coconut source)

    @_coconut_tco  #488 (line in Coconut source)
    def draw(f: FormField[T.Any, T.Any, T.Any, _coconut_typevar_N_26]) -> Widget[_coconut_typevar_N_26]:  #488 (line in Coconut source)
        focused = current == Just(f.formFieldName)  #489 (line in Coconut source)
        shown = f.formFieldRender(focused, made.formFieldState)  #490 (line in Coconut source)
        marked = (  #491 (line in Coconut source)
            shown  #492 (line in Coconut source)
            if _is_valid(f, made.formFieldState)  #493 (line in Coconut source)
            else forceAttr(invalidFormInputAttr, shown))  #494 (line in Coconut source)
        if focused and mode == ShowFocusedFieldOnly():  #496 (line in Coconut source)
            return _coconut_tail_call_of(visible)(marked)  #496 (line in Coconut source)
        return marked  #496 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"FormField": lambda: FormField, "T": lambda: T, "_coconut_typevar_N_26": lambda: _coconut_typevar_N_26, "Widget": lambda: Widget})  #488 (line in Coconut source)


    together = made.formFieldConcat([draw(f) for f in made.formFields])  #498 (line in Coconut source)
    helped = made.formFieldRenderHelper(  #499 (line in Coconut source)
        visible(together) if has_focus and mode == ShowCompositeField() else together)  #500 (line in Coconut source)
    if has_focus and mode == ShowAugmentedField():  #502 (line in Coconut source)
        return _coconut_tail_call_of(visible)(helped)  #502 (line in Coconut source)
    return helped  #502 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFormFieldState)  #479 (line in Coconut source)


_coconut_typevar_S_13 = _coconut.typing.TypeVar("_coconut_typevar_S_13", infer_variance=True)  #509 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #509 (line in Coconut source)
_coconut_typevar_N_27 = _coconut.typing.TypeVar("_coconut_typevar_N_27", infer_variance=True)  #509 (line in Coconut source)

@do  #508 (line in Coconut source)
@_coconut_lazy_annotated  #509 (line in Coconut source)
async def handleFormEvent(  #509 (line in Coconut source)
    event: BrickEvent[_coconut_typevar_N_27, _coconut_typevar_E_13]  #510 (line in Coconut source)
    ) -> EventM[_coconut_typevar_N_27, Form[_coconut_typevar_S_13, _coconut_typevar_E_13, _coconut_typevar_N_27], Unit]:  #511 (line in Coconut source)
    """
    handleFormEvent :: Eq n => BrickEvent n e -> EventM n (Form s e n) ()
    -- tab and backtab go to another field, and so do the arrow keys for the
    --  options of one that has several; anything else is for the field with
    --  the focus, or the one that was clicked
    """  #517 (line in Coconut source)
    form: Form[_coconut_typevar_S_13, _coconut_typevar_E_13, _coconut_typevar_N_27] = await get  #518 (line in Coconut source)
    current = focusGetCurrent(form.formFocus)  #519 (line in Coconut source)
    _coconut_case_match_to_1 = (event, current)  #520 (line in Coconut source)
    if not TYPE_CHECKING:  #521 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_temp_9 = _coconut_match_temp_10 = _coconut_sentinel  #521 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #521 (line in Coconut source)
    if not TYPE_CHECKING:  #521 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #521 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #521 (line in Coconut source)
        if TYPE_CHECKING:  #521 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #521 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #521 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #521 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_case_match_to_1[0]  #521 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_11, VtyEvent if TYPE_CHECKING or _coconut_type(VtyEvent) is _coconut_type else _coconut_checkable(VtyEvent)):  #521 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_11, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #521 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_8[0]  #521 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey)):  #521 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_12, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #521 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #521 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_9[0]  #521 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_9[1]  #521 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_13, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar))) and ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 0):  #521 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
                                if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[0] == "\t"):  #521 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #521 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #521 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (VtyEvent(EvKey(KChar("\\t"), ())), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #521 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #521 (line in Coconut source)
        return modify(_coconut_partial(_refocused, focusNext))  #522 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #523 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #523 (line in Coconut source)
            if TYPE_CHECKING:  #523 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #523 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #523 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #523 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_1[0]  #523 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_16 or _coconut.isinstance(_coconut_match_temp_16, VtyEvent if TYPE_CHECKING or _coconut_type(VtyEvent) is _coconut_type else _coconut_checkable(VtyEvent))):  #523 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, VtyEvent, 'VtyEvent', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #523 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #523 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #523 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_18 or _coconut.isinstance(_coconut_match_temp_18, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #523 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #523 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #523 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_19[0]  #523 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_19[1]  #523 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_20, KBackTab if TYPE_CHECKING or _coconut_type(KBackTab) is _coconut_type else _coconut_checkable(KBackTab))) and ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 0):  #523 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, KBackTab, 'KBackTab', 0)  # type: _coconut_matched_fields  #523 (line in Coconut source)
                                    if _coconut_match_temp_22 is not None:  #523 (line in Coconut source)
                                        _coconut_case_match_check_1 = True  #523 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #523 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (VtyEvent(EvKey(KBackTab(), ())), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #523 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #523 (line in Coconut source)
            return modify(_coconut_partial(_refocused, focusPrev))  #524 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #525 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #525 (line in Coconut source)
            if TYPE_CHECKING:  #525 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #525 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #525 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #525 (line in Coconut source)
                name = _coconut.unmatched  #525 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #525 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_1[0]  #525 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, MouseDown if TYPE_CHECKING or _coconut_type(MouseDown) is _coconut_type else _coconut_checkable(MouseDown)):  #525 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, MouseDown, 'MouseDown', 4)  # type: _coconut_matched_fields  #525 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #525 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #525 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #525 (line in Coconut source)
            if _coconut_case_match_check_1:  #525 (line in Coconut source)
                name = _coconut_match_set_name_name  #525 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #525 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (MouseDown(name, _, _, _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #525 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #525 (line in Coconut source)
            if TYPE_CHECKING:  #525 (line in Coconut source)
                assert _coconut.isinstance(event, MouseDown)  #525 (line in Coconut source)
            await modify(_coconut_partial(setFormFocus, name))  #526 (line in Coconut source)
            return _handle_field(event, name)  #527 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #528 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #528 (line in Coconut source)
                assert not _coconut.isinstance(event, _coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown)  #528 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], _coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown)  #528 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1])  #528 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #528 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #528 (line in Coconut source)
                name = _coconut.unmatched  #528 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #528 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_case_match_to_1[0]  #528 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, MouseUp if TYPE_CHECKING or _coconut_type(MouseUp) is _coconut_type else _coconut_checkable(MouseUp)):  #528 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, MouseUp, 'MouseUp', 3)  # type: _coconut_matched_fields  #528 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #528 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #528 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #528 (line in Coconut source)
            if _coconut_case_match_check_1:  #528 (line in Coconut source)
                name = _coconut_match_set_name_name  #528 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #528 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (MouseUp(name, _, _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #528 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                assert (_coconut.isinstance(event, MouseUp)) and not _coconut.isinstance(event, _coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown)  #528 (line in Coconut source)
            await modify(_coconut_partial(setFormFocus, name))  #529 (line in Coconut source)
            return _handle_field(event, name)  #530 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #531 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #531 (line in Coconut source)
            if TYPE_CHECKING:  #531 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #532 (line in Coconut source)
                assert not _coconut.isinstance(event, _coconut.unhandled_data_type(MouseUp, 3)[0] or MouseUp)  #532 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], (_coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown, _coconut.unhandled_data_type(MouseUp, 3)[0] or MouseUp))  #531 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1])  #532 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #531 (line in Coconut source)
                _coconut_match_set_name_key = _coconut.unmatched  #531 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #531 (line in Coconut source)
                _coconut_match_temp_27 = _coconut.unmatched  #531 (line in Coconut source)
                key = _coconut.unmatched  #532 (line in Coconut source)
                name = _coconut.unmatched  #533 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #531 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_case_match_to_1[0]  #531 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_case_match_to_1[1]  #531 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_28 or  #531 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_28, VtyEvent if TYPE_CHECKING or  #532 (line in Coconut source)
                    _coconut_type(  #531 (line in Coconut source)
                    VtyEvent) is _coconut_type else _coconut_checkable(VtyEvent)))) and (_coconut.isinstance(_coconut_match_temp_29,  #532 (line in Coconut source)
                    Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #533 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, VtyEvent, 'VtyEvent', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #531 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                    if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_10 is not None):  #531 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30[0]  #531 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[0]  #531 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_31 or  #531 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_31, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #532 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_31 else _coconut_match_temp_31  # type: _coconut_matched_fields  #531 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #531 (line in Coconut source)
                                _coconut_match_set_name_key = _coconut_match_temp_32[0]  #531 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_temp_32[0]  #531 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_32[1]  #531 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 0):  #531 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #531 (line in Coconut source)
            if _coconut_case_match_check_1:  #531 (line in Coconut source)
                _coconut_case_match_check_1 = False  #531 (line in Coconut source)
                if not _coconut_case_match_check_1:  #531 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, KUp if TYPE_CHECKING or _coconut_type(KUp) is _coconut_type else _coconut_checkable(KUp)):  #531 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_27, KUp, 'KUp', 0)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #531 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #531 (line in Coconut source)

                if not _coconut_case_match_check_1:  #531 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_27  #531 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, KDown if TYPE_CHECKING or _coconut_type(KDown) is _coconut_type else _coconut_checkable(KDown)):  #531 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, KDown, 'KDown', 0)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #531 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #531 (line in Coconut source)

                if not _coconut_case_match_check_1:  #531 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_27  #531 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, KLeft if TYPE_CHECKING or _coconut_type(KLeft) is _coconut_type else _coconut_checkable(KLeft)):  #531 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, KLeft, 'KLeft', 0)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #531 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #531 (line in Coconut source)

                if not _coconut_case_match_check_1:  #531 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_27  #531 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, KRight if TYPE_CHECKING or _coconut_type(KRight) is _coconut_type else _coconut_checkable(KRight)):  #531 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, KRight, 'KRight', 0)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #531 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #531 (line in Coconut source)

            if _coconut_case_match_check_1:  #531 (line in Coconut source)
                key = _coconut_match_set_name_key  #531 (line in Coconut source)
                name = _coconut_match_set_name_name  #531 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #531 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (VtyEvent(EvKey((KUp() or KDown() or KLeft() or KRight()) as key, ())), Just(name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #531 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #531 (line in Coconut source)
            if TYPE_CHECKING:  #531 (line in Coconut source)
                assert (_coconut.isinstance(event, VtyEvent)) and not _coconut.isinstance(event, (_coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown, _coconut.unhandled_data_type(MouseUp, 3)[0] or MouseUp))  #532 (line in Coconut source)
                assert _coconut.isinstance(key, (KUp, KDown, KLeft, KRight))  #532 (line in Coconut source)
            group = next((  #535 (line in Coconut source)
                _names(made)  #536 (line in Coconut source)
                for made in form.formFieldStates  #537 (line in Coconut source)
                if len(made.formFields) > 1 and name in _names(made))  #538 (line in Coconut source)
                , None)  #539 (line in Coconut source)
            if group is None:  #540 (line in Coconut source)
                return _handle_field(event, name)  #541 (line in Coconut source)
            step = 1 if (isinstance)(key, (KDown, KRight)) else -1  #542 (line in Coconut source)
            return modify(_coconut_partial(setFormFocus, group[(group.index(name) + step) % len(group)]))  #543 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #544 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #544 (line in Coconut source)
            if TYPE_CHECKING:  #544 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #544 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], (_coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown, _coconut.unhandled_data_type(MouseUp, 3)[0] or MouseUp))  #544 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1])  #544 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #544 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #544 (line in Coconut source)
                name = _coconut.unmatched  #544 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #544 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_case_match_to_1[1]  #544 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_match_temp_41 or _coconut.isinstance(_coconut_match_temp_41, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #544 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_41 else _coconut_match_temp_41  # type: _coconut_matched_fields  #544 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #544 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_42[0]  #544 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #544 (line in Coconut source)
            if _coconut_case_match_check_1:  #544 (line in Coconut source)
                name = _coconut_match_set_name_name  #544 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #544 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #544 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #544 (line in Coconut source)
            if TYPE_CHECKING:  #544 (line in Coconut source)
                assert not _coconut.isinstance(event, (_coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown, _coconut.unhandled_data_type(MouseUp, 3)[0] or MouseUp))  #544 (line in Coconut source)
            return _handle_field(event, name)  #545 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #546 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #546 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], (_coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown, _coconut.unhandled_data_type(MouseUp, 3)[0] or MouseUp))  #546 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1])  #546 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #546 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #546 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_case_match_to_1[1]  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #546 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #546 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #546 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #546 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #546 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #546 (line in Coconut source)
            return pure(())  #547 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #520 (line in Coconut source)
        if TYPE_CHECKING:  #520 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #520 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 2:  #520 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_1[0]  #520 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut_case_match_to_1[1]  #520 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(MouseUp, 3)[0] or MouseUp):  #520 (line in Coconut source)
                    _coconut.match_already_handled()  #520 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(VtyEvent, 1)[0] or VtyEvent):  #520 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #520 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(VtyEvent)(_coconut_exhaustiveness_field_0))[0]  #520 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(EvKey, 2)[0] or EvKey):  #520 (line in Coconut source)
                        _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(EvKey)(_coconut_exhaustiveness_field_2))[0]  #520 (line in Coconut source)
                        _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(EvKey)(_coconut_exhaustiveness_field_2))[1]  #520 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KChar, 1)[0] or KChar) and (_coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KBackTab, 0)[0] or KBackTab) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KUp, 0)[0] or KUp) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight)) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KBackTab, 0)[0] or KBackTab) and (_coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KUp, 0)[0] or KUp) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight)) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KUp, 0)[0] or KUp) and (_coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight)) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown) and (_coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight)) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft) and _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight):  #520 (line in Coconut source)
                            _coconut.match_already_handled()  #520 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KChar, 1)[0] or KChar):  #520 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #520 (line in Coconut source)
                            _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(KChar)(_coconut_exhaustiveness_field_3))[0]  #520 (line in Coconut source)
                            if _coconut_exhaustiveness_field_5 == "\t":  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #520 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                        _coconut.match_already_handled()  #520 (line in Coconut source)
                                    else:  #520 (line in Coconut source)
                                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                            else:  #520 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_5)  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KBackTab, 0)[0] or KBackTab):  #520 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #520 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #520 (line in Coconut source)
                                _coconut.match_already_handled()  #520 (line in Coconut source)
                            else:  #520 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KUp, 0)[0] or KUp):  #520 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #520 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                            else:  #520 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KDown, 0)[0] or KDown):  #520 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #520 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                            else:  #520 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KLeft, 0)[0] or KLeft):  #520 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #520 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                            else:  #520 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(KRight, 0)[0] or KRight):  #520 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #520 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 0:  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                            else:  #520 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                    _coconut.match_already_handled()  #520 (line in Coconut source)
                                else:  #520 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                        else:  #520 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #520 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                                _coconut.match_already_handled()  #520 (line in Coconut source)
                            else:  #520 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                    else:  #520 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #520 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                            _coconut.match_already_handled()  #520 (line in Coconut source)
                        else:  #520 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                else:  #520 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #520 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #520 (line in Coconut source)
                        _coconut.match_already_handled()  #520 (line in Coconut source)
                    else:  #520 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #520 (line in Coconut source)
            else:  #520 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #520 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #520 (line in Coconut source)
            assert not _coconut.isinstance(current, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #520 (line in Coconut source)


_coconut_typevar_S_14 = _coconut.typing.TypeVar("_coconut_typevar_S_14", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_N_28 = _coconut.typing.TypeVar("_coconut_typevar_N_28", infer_variance=True)  #551 (line in Coconut source)

@do  #550 (line in Coconut source)
@_coconut_lazy_annotated  #551 (line in Coconut source)
async def _handle_field(  #551 (line in Coconut source)
    event: BrickEvent[_coconut_typevar_N_28, _coconut_typevar_E_14],  #552 (line in Coconut source)
    name:  #553 (line in Coconut source)
    _coconut_typevar_N_28) -> EventM[_coconut_typevar_N_28, Form[_coconut_typevar_S_14, _coconut_typevar_E_14, _coconut_typevar_N_28], Unit]:  #554 (line in Coconut source)
    form: Form[_coconut_typevar_S_14, _coconut_typevar_E_14, _coconut_typevar_N_28] = await get  #555 (line in Coconut source)
    found = [  #556 (line in Coconut source)
        (n, made, f)  #557 (line in Coconut source)
        for n, made in enumerate(form.formFieldStates)  #558 (line in Coconut source)
        for f in made.formFields  #559 (line in Coconut source)
        if f.formFieldName == name]  #560 (line in Coconut source)
    if not found:  #562 (line in Coconut source)
        return pure(())  #563 (line in Coconut source)
    n, made, f = found[0]  #564 (line in Coconut source)
    after = await nestEventM_(made.formFieldState, f.formFieldHandleEvent(event))  #565 (line in Coconut source)
    value = f.formFieldValidate(after)  #566 (line in Coconut source)
    # (what isn't valid is only in the field)
    return put(form._replace(  #568 (line in Coconut source)
        formState=set(  #569 (line in Coconut source)
            made.formFieldLens, value.x, form.formState  #570 (line in Coconut source)
        ) if (isinstance)(value, Just) else form.formState,  #571 (line in Coconut source)
        formFieldStates=(  #572 (line in Coconut source)
            *form.formFieldStates[:n],  #573 (line in Coconut source)
            made._replace(formFieldState=after),  #574 (line in Coconut source)
            *form.formFieldStates[n + 1:])))  #575 (line in Coconut source)



__all__ = [  #580 (line in Coconut source)
    "FormField",  #581 (line in Coconut source)
    "FormFieldVisibilityMode",  #582 (line in Coconut source)
    "FormFieldState",  #583 (line in Coconut source)
    "Form",  #584 (line in Coconut source)
    "newForm",  #585 (line in Coconut source)
    "updateFormState",  #586 (line in Coconut source)
    "setFormFocus",  #587 (line in Coconut source)
    "setFormConcat",  #588 (line in Coconut source)
    "setFieldConcat",  #589 (line in Coconut source)
    "setFieldVisibilityMode",  #590 (line in Coconut source)
    "setFieldValid",  #591 (line in Coconut source)
    "invalidFields",  #592 (line in Coconut source)
    "allFieldsValid",  #593 (line in Coconut source)
    "formAttr",  #594 (line in Coconut source)
    "invalidFormInputAttr",  #595 (line in Coconut source)
    "focusedFormInputAttr",  #596 (line in Coconut source)
    "checkboxField",  #597 (line in Coconut source)
    "checkboxCustomField",  #598 (line in Coconut source)
    "radioField",  #599 (line in Coconut source)
    "radioCustomField",  #600 (line in Coconut source)
    "listField",  #601 (line in Coconut source)
    "editField",  #602 (line in Coconut source)
    "editTextField",  #603 (line in Coconut source)
    "editPasswordField",  #604 (line in Coconut source)
    "editShowableField",  #605 (line in Coconut source)
    "editShowableFieldWithValidate",  #606 (line in Coconut source)
    "renderForm",  #607 (line in Coconut source)
    "renderFormFieldState",  #608 (line in Coconut source)
    "handleFormEvent", "_coconut_op_U40_U40_U3d",  #609 (line in Coconut source)
    "ShowFocusedFieldOnly",  #611 (line in Coconut source)
    "ShowCompositeField",  #612 (line in Coconut source)
    "ShowAugmentedField"]  #613 (line in Coconut source)
