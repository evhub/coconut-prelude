#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e20c013

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Brick/Widgets/Dialog.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Widgets.Dialog: a box in front of everything else, with buttons.

    question = dialog(Just(str_("Quit?")), Just(("yes", [("Yes", "yes", True), ("No", "no", False)])), 50)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Brick.AttrMap import attrName  #11 (line in Coconut source)
from prelude.Brick.Focus import FocusRing  #12 (line in Coconut source)
from prelude.Brick.Focus import focusGetCurrent  #12 (line in Coconut source)
from prelude.Brick.Focus import focusNext  #12 (line in Coconut source)
from prelude.Brick.Focus import focusPrev  #12 (line in Coconut source)
from prelude.Brick.Focus import focusRing  #12 (line in Coconut source)
from prelude.Brick.Focus import focusSetCurrent  #12 (line in Coconut source)
from prelude.Brick.Types.Common import Location  #20 (line in Coconut source)
from prelude.Brick.Types.EventM import EventM  #21 (line in Coconut source)
from prelude.Brick.Types.EventM import modify  #21 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #22 (line in Coconut source)
from prelude.Brick.Widgets.Border import border  #23 (line in Coconut source)
from prelude.Brick.Widgets.Border import borderWithLabel  #23 (line in Coconut source)
from prelude.Brick.Widgets.Center import centerLayer  #24 (line in Coconut source)
from prelude.Brick.Widgets.Center import hCenter  #24 (line in Coconut source)
from prelude.Brick.Widgets.Core import clickable  #25 (line in Coconut source)
from prelude.Brick.Widgets.Core import hBox  #25 (line in Coconut source)
from prelude.Brick.Widgets.Core import hLimit  #25 (line in Coconut source)
from prelude.Brick.Widgets.Core import putCursor  #25 (line in Coconut source)
from prelude.Brick.Widgets.Core import str_  #25 (line in Coconut source)
from prelude.Brick.Widgets.Core import vBox  #25 (line in Coconut source)
from prelude.Brick.Widgets.Core import withAttr  #25 (line in Coconut source)
from prelude.Brick.Widgets.Core import withDefAttr  #25 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #35 (line in Coconut source)
from prelude.Data.List import intersperse  #36 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  #37 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Event  #37 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBackTab  #37 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #37 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KLeft  #37 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KRight  #37 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_fields_Dialog(_coconut.typing.Tuple['Maybe[Widget[_coconut_typevar_N_0]]', 'T.Tuple[(_coconut.typing.Tuple[str, _coconut_typevar_N_0, _coconut_typevar_A_0]), ...]', 'int', 'FocusRing[_coconut_typevar_N_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_N_0]):  #47 (line in Coconut source)
        __match_args__ = ('dialogTitle', 'dialogButtons', 'dialogWidth', 'dialogFocus')  #47 (line in Coconut source)
        def __new__(cls,  #47 (line in Coconut source)
            dialogTitle: 'Maybe[Widget[_coconut_typevar_N_0]]',  #48 (line in Coconut source)
            dialogButtons: 'T.Tuple[(_coconut.typing.Tuple[str, _coconut_typevar_N_0, _coconut_typevar_A_0]), ...]',  #49 (line in Coconut source)
            dialogWidth: 'int',  #50 (line in Coconut source)
            dialogFocus: 'FocusRing[_coconut_typevar_N_0]'):  #51 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def dialogTitle(self) -> 'Maybe[Widget[_coconut_typevar_N_0]]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def dialogButtons(self) -> 'T.Tuple[(_coconut.typing.Tuple[str, _coconut_typevar_N_0, _coconut_typevar_A_0]), ...]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def dialogWidth(self) -> 'int':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def dialogFocus(self) -> 'FocusRing[_coconut_typevar_N_0]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields_Dialog(_coconut.typing.NamedTuple("Dialog", [("dialogTitle", 'Maybe[Widget[_coconut_typevar_N_0]]'), ("dialogButtons", 'T.Tuple[(_coconut.typing.Tuple[str, _coconut_typevar_N_0, _coconut_typevar_A_0]), ...]'), ("dialogWidth", 'int'), ("dialogFocus", 'FocusRing[_coconut_typevar_N_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_N_0]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class Dialog(_coconut_data_fields_Dialog[_coconut_typevar_A_0, _coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_N_0]):  #47 (line in Coconut source)
    """
    data Dialog a n = Dialog {dialogTitle :: Maybe (Widget n), dialogButtons :: [(String, n, a)],
        dialogWidth :: Int, …} -- each button has a label, a name, and what choosing it means
    """  #56 (line in Coconut source)


#: dialogTitleL, dialogButtonsL, dialogWidthL :: Lens'
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('dialogTitle', 'dialogButtons', 'dialogWidth', 'dialogFocus')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        dialogTitle: Maybe[Widget[_coconut_typevar_N_0]]  #47 (line in Coconut source)
        dialogButtons: T.Tuple[(_coconut.typing.Tuple[str, _coconut_typevar_N_0, _coconut_typevar_A_0]), ...]  #47 (line in Coconut source)
        dialogWidth: int  #47 (line in Coconut source)
        dialogFocus: FocusRing[_coconut_typevar_N_0]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dialogTitle, dialogButtons, dialogWidth, dialogFocus,) = _coconut.data_field_getters(4)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dialogTitle', 'dialogButtons', 'dialogWidth', 'dialogFocus'))  #47 (line in Coconut source)

dialogTitleL = field("dialogTitle")  #60 (line in Coconut source)
dialogButtonsL = field("dialogButtons")  #61 (line in Coconut source)
dialogWidthL = field("dialogWidth")  #62 (line in Coconut source)

#: dialogAttr, buttonAttr, buttonSelectedAttr :: AttrName
dialogAttr = attrName("dialog")  #65 (line in Coconut source)
buttonAttr = attrName("button")  #66 (line in Coconut source)
buttonSelectedAttr = buttonAttr + attrName("selected")  #67 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #70 (line in Coconut source)

def dialog(  #70 (line in Coconut source)
    title: Maybe[Widget[_coconut_typevar_N_1]],  #71 (line in Coconut source)
    buttons: Maybe[(_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut_typevar_N_1, _coconut_typevar_A_1])]])],  #72 (line in Coconut source)
    width: int  #73 (line in Coconut source)
    ) -> Dialog[_coconut_typevar_A_1, _coconut_typevar_N_1]:  #74 (line in Coconut source)
    """
    dialog :: Eq n => Maybe (Widget n) -> Maybe (n, [(String, n, a)]) -> Int -> Dialog a n
    -- with the name of the button that's selected at first
    """  #78 (line in Coconut source)
    _coconut_case_match_to_0 = buttons  #79 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #80 (line in Coconut source)
        _coconut_match_set_name_first = _coconut_sentinel  #80 (line in Coconut source)
        _coconut_match_set_name_entries = _coconut_sentinel  #80 (line in Coconut source)
        first = _coconut_sentinel  #80 (line in Coconut source)
        entries = _coconut_sentinel  #80 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #80 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #80 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #80 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #80 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_1[0]  #80 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_match_temp_1[1]  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
    if _coconut_case_match_check_0:  #80 (line in Coconut source)
        first = _coconut_match_set_name_first  #80 (line in Coconut source)
        entries = _coconut_match_set_name_entries  #80 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #80 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((first, entries)) = Dialog(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
        return Dialog(  #80 (line in Coconut source)
            title, tuple(entries), width, focusSetCurrent(first, focusRing([name for _, name, _ in entries])))  #81 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #83 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #83 (line in Coconut source)
                _coconut_case_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
            return Dialog(title, (), width, focusRing([]))  #83 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #79 (line in Coconut source)
                _coconut.match_already_handled()  #79 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #79 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #79 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_0)[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #79 (line in Coconut source)
                    _coconut.match_already_handled()  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #79 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #79 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #79 (line in Coconut source)

    raise _coconut_MatchError('match buttons:', _coconut_case_match_to_0)  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dialog)  #70 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def handleDialogEvent(event: Event) -> EventM[T.Any, Dialog[T.Any, T.Any], Unit]:  #86 (line in Coconut source)
    """handleDialogEvent :: Event -> EventM n (Dialog a n) () -- tab and the arrow keys"""  #87 (line in Coconut source)
    _coconut_case_match_to_1 = event  #88 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #89 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_sentinel  #89 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, EvKey):  #89 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #89 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_temp_4[0]  #89 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[1]  #89 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 0):  #89 (line in Coconut source)
                _coconut_case_match_check_1 = True  #89 (line in Coconut source)
    if _coconut_case_match_check_1:  #89 (line in Coconut source)
        _coconut_case_match_check_1 = False  #89 (line in Coconut source)
        if not _coconut_case_match_check_1:  #89 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_3, KChar):  #89 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_3, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == "\t"):  #89 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #89 (line in Coconut source)

        if not _coconut_case_match_check_1:  #89 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_temp_3  #89 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_7, KRight):  #89 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, KRight, 'KRight', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #89 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #89 (line in Coconut source)

    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #89 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("\\t") or KRight(), ()) = modify(_focused$(focusNext))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #89 (line in Coconut source)
        return _coconut_tail_call_of(modify)(_coconut_partial(_focused, focusNext))  #89 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #90 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_sentinel  #90 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, EvKey):  #90 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #90 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_temp_10[0]  #90 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_temp_10[1]  #90 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 0):  #90 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #90 (line in Coconut source)
        if _coconut_case_match_check_1:  #90 (line in Coconut source)
            _coconut_case_match_check_1 = False  #90 (line in Coconut source)
            if not _coconut_case_match_check_1:  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, KBackTab):  #90 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_9, KBackTab, 'KBackTab', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #90 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #90 (line in Coconut source)

            if not _coconut_case_match_check_1:  #90 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_temp_9  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, KLeft):  #90 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, KLeft, 'KLeft', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #90 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #90 (line in Coconut source)

        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #90 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KBackTab() or KLeft(), ()) = modify(_focused$(focusPrev))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #90 (line in Coconut source)
            return _coconut_tail_call_of(modify)(_coconut_partial(_focused, focusPrev))  #90 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleDialogEvent)  #86 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def _focused(func: _coconut.typing.Callable[[FocusRing[_coconut_typevar_N_2]], FocusRing[_coconut_typevar_N_2]], d: Dialog[_coconut_typevar_A_2, _coconut_typevar_N_2]) -> Dialog[_coconut_typevar_A_2, _coconut_typevar_N_2]:  #94 (line in Coconut source)
    return _coconut_tail_call_of(d._replace)(dialogFocus=func(d.dialogFocus))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_focused)  #94 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def setDialogFocus(name: _coconut_typevar_N_3, d: Dialog[_coconut_typevar_A_3, _coconut_typevar_N_3]) -> Dialog[_coconut_typevar_A_3, _coconut_typevar_N_3]:  #98 (line in Coconut source)
    """setDialogFocus :: Eq n => n -> Dialog a n -> Dialog a n"""  #99 (line in Coconut source)
    return _coconut_tail_call_of(_focused)(_coconut_partial(focusSetCurrent, name), d)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDialogFocus)  #98 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def getDialogFocus(d: Dialog[_coconut_typevar_A_4, _coconut_typevar_N_4]) -> Maybe[_coconut_typevar_N_4]:  #103 (line in Coconut source)
    """getDialogFocus :: Dialog a n -> Maybe n"""  #104 (line in Coconut source)
    return _coconut_tail_call_of(focusGetCurrent)(d.dialogFocus)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDialogFocus)  #103 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #108 (line in Coconut source)

def dialogSelection(d: Dialog[_coconut_typevar_A_5, _coconut_typevar_N_5]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_N_5, _coconut_typevar_A_5])]:  #108 (line in Coconut source)
    """dialogSelection :: Eq n => Dialog a n -> Maybe (n, a) -- the button that has the focus"""  #109 (line in Coconut source)
    return next((  #110 (line in Coconut source)
            Just((name, x))  #112 (line in Coconut source)
            for _, name, x in d.dialogButtons  #113 (line in Coconut source)
            if Just(name) == getDialogFocus(d)),  #114 (line in Coconut source)
        nothing)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dialogSelection)  #108 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def renderDialog(d: Dialog[_coconut_typevar_A_6, _coconut_typevar_N_6], body: Widget[_coconut_typevar_N_6]) -> Widget[_coconut_typevar_N_6]:  #120 (line in Coconut source)
    """renderDialog :: Ord n => Dialog a n -> Widget n -> Widget n -- around what it says; it's a layer of its own"""  #121 (line in Coconut source)

    @_coconut_tco  #123 (line in Coconut source)
    def button(label: str, name: _coconut_typevar_N_6) -> Widget[_coconut_typevar_N_6]:  #123 (line in Coconut source)
        chosen = Just(name) == getDialogFocus(d)  #124 (line in Coconut source)
        shown = clickable(  #125 (line in Coconut source)
            name,  #126 (line in Coconut source)
            withAttr(buttonSelectedAttr if chosen else buttonAttr, str_(f"  {label}  ")))  #127 (line in Coconut source)
        if chosen:  #129 (line in Coconut source)
            return _coconut_tail_call_of(putCursor)(name, Location(1, 0), shown)  #129 (line in Coconut source)
        return shown  #129 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(button, None, lambda: {"str": lambda: str, "_coconut_typevar_N_6": lambda: _coconut_typevar_N_6, "Widget": lambda: Widget})  #123 (line in Coconut source)


    buttons = hBox(  #131 (line in Coconut source)
        intersperse(  #132 (line in Coconut source)
            str_("   "), [button(label, name) for label, name, _ in d.dialogButtons]))  #133 (line in Coconut source)
    inside = vBox([body, hCenter(buttons)])  #136 (line in Coconut source)
    _coconut_case_match_to_2 = d.dialogTitle  #137 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #138 (line in Coconut source)
    if TYPE_CHECKING:  #138 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #138 (line in Coconut source)
        _coconut_match_set_name_title = _coconut_sentinel  #138 (line in Coconut source)
        title = _coconut_sentinel  #138 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #138 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #138 (line in Coconut source)
            _coconut_match_set_name_title = _coconut_match_temp_15[0]  #138 (line in Coconut source)
            _coconut_case_match_check_2 = True  #138 (line in Coconut source)
    if _coconut_case_match_check_2:  #138 (line in Coconut source)
        title = _coconut_match_set_name_title  #138 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            try: assert _coconut.isinstance(d.dialogTitle, Just)  #138 (line in Coconut source)
            finally: pass  #138 (line in Coconut source)
        boxed = borderWithLabel(title, inside)  #138 (line in Coconut source)
    else:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #139 (line in Coconut source)
            try: assert not _coconut.isinstance(d.dialogTitle, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #139 (line in Coconut source)
            finally: pass  #139 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #139 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #139 (line in Coconut source)
                _coconut_case_match_check_2 = True  #139 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                try: assert _coconut.isinstance(d.dialogTitle, Nothing)  #139 (line in Coconut source)
                finally: pass  #139 (line in Coconut source)
            boxed = border(inside)  #139 (line in Coconut source)
        else:  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #137 (line in Coconut source)
                    _coconut.match_already_handled()  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #137 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #137 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #137 (line in Coconut source)
                raise _coconut_MatchError('boxed = match d.dialogTitle:', _coconut_case_match_to_2)  #137 (line in Coconut source)

    return _coconut_tail_call_of(centerLayer)(withDefAttr(dialogAttr, hLimit(d.dialogWidth, boxed)))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDialog)  #120 (line in Coconut source)


__all__ = [  #143 (line in Coconut source)
    "Dialog",  #144 (line in Coconut source)
    "dialogTitleL",  #145 (line in Coconut source)
    "dialogButtonsL",  #146 (line in Coconut source)
    "dialogWidthL",  #147 (line in Coconut source)
    "dialogAttr",  #148 (line in Coconut source)
    "buttonAttr",  #149 (line in Coconut source)
    "buttonSelectedAttr",  #150 (line in Coconut source)
    "dialog",  #151 (line in Coconut source)
    "handleDialogEvent",  #152 (line in Coconut source)
    "setDialogFocus",  #153 (line in Coconut source)
    "getDialogFocus",  #154 (line in Coconut source)
    "dialogSelection",  #155 (line in Coconut source)
    "renderDialog"]  #156 (line in Coconut source)
