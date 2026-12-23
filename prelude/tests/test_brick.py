#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53b02235

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_brick.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Brick."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Either  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Unit  #7 (line in Coconut source)
from prelude import either  #7 (line in Coconut source)
from prelude import error  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.Brick import App  #10 (line in Coconut source)
from prelude.Brick import AppEvent  #10 (line in Coconut source)
from prelude.Brick import BrickEvent  #10 (line in Coconut source)
from prelude.Brick import EventM  #10 (line in Coconut source)
from prelude.Brick import Horizontal  #10 (line in Coconut source)
from prelude.Brick import Location  #10 (line in Coconut source)
from prelude.Brick import Max  #10 (line in Coconut source)
from prelude.Brick import MouseDown  #10 (line in Coconut source)
from prelude.Brick import OnRight  #10 (line in Coconut source)
from prelude.Brick import Pad  #10 (line in Coconut source)
from prelude.Brick import Vertical  #10 (line in Coconut source)
from prelude.Brick import VtyEvent  #10 (line in Coconut source)
from prelude.Brick import Widget  #10 (line in Coconut source)
from prelude.Brick import attrMap  #10 (line in Coconut source)
from prelude.Brick import attrMapLookup  #10 (line in Coconut source)
from prelude.Brick import attrName  #10 (line in Coconut source)
from prelude.Brick import attrNameComponents  #10 (line in Coconut source)
from prelude.Brick import cached  #10 (line in Coconut source)
from prelude.Brick import clickable  #10 (line in Coconut source)
from prelude.Brick import continueWithoutRedraw  #10 (line in Coconut source)
from prelude.Brick import cropBottomBy  #10 (line in Coconut source)
from prelude.Brick import cropLeftBy  #10 (line in Coconut source)
from prelude.Brick import customMainWithVty  #10 (line in Coconut source)
from prelude.Brick import emptyWidget  #10 (line in Coconut source)
from prelude.Brick import fg  #10 (line in Coconut source)
from prelude.Brick import fill  #10 (line in Coconut source)
from prelude.Brick import forceAttrMap  #10 (line in Coconut source)
from prelude.Brick import hBox  #10 (line in Coconut source)
from prelude.Brick import hLimit  #10 (line in Coconut source)
from prelude.Brick import hLimitPercent  #10 (line in Coconut source)
from prelude.Brick import halt  #10 (line in Coconut source)
from prelude.Brick import invalidateCache  #10 (line in Coconut source)
from prelude.Brick import joinBorders  #10 (line in Coconut source)
from prelude.Brick import lookupExtent  #10 (line in Coconut source)
from prelude.Brick import lookupViewport  #10 (line in Coconut source)
from prelude.Brick import mapAttrName  #10 (line in Coconut source)
from prelude.Brick import modify  #10 (line in Coconut source)
from prelude.Brick import on  #10 (line in Coconut source)
from prelude.Brick import padAll  #10 (line in Coconut source)
from prelude.Brick import padLeft  #10 (line in Coconut source)
from prelude.Brick import renderWidget  #10 (line in Coconut source)
from prelude.Brick import reportExtent  #10 (line in Coconut source)
from prelude.Brick import showFirstCursor  #10 (line in Coconut source)
from prelude.Brick import suspendAndResume  #10 (line in Coconut source)
from prelude.Brick import str_  #10 (line in Coconut source)
from prelude.Brick import strWrap  #10 (line in Coconut source)
from prelude.Brick import translateLayer  #10 (line in Coconut source)
from prelude.Brick import txt  #10 (line in Coconut source)
from prelude.Brick import txtWrap  #10 (line in Coconut source)
from prelude.Brick import vBox  #10 (line in Coconut source)
from prelude.Brick import vLimit  #10 (line in Coconut source)
from prelude.Brick import viewport  #10 (line in Coconut source)
from prelude.Brick import viewportScroll  #10 (line in Coconut source)
from prelude.Brick import visible  #10 (line in Coconut source)
from prelude.Brick import withAttr  #10 (line in Coconut source)
from prelude.Brick import withBorderStyle  #10 (line in Coconut source)
from prelude.Brick import withVScrollBars  #10 (line in Coconut source)
from prelude.Brick import get  #10 (line in Coconut source)
from prelude.Brick import _coconut_op_U3c_U2b_U3e  #70 (line in Coconut source)
from prelude.Brick import _coconut_op_U3c_U3d_U3e  #70 (line in Coconut source)
from prelude.Brick.Animation import Animation  #71 (line in Coconut source)
from prelude.Brick.Animation import Once  #71 (line in Coconut source)
from prelude.Brick.Animation import newClip_  #71 (line in Coconut source)
from prelude.Brick.Animation import pingPongClip  #71 (line in Coconut source)
from prelude.Brick.Animation import renderAnimation  #71 (line in Coconut source)
from prelude.Brick.Animation import reverseClip  #71 (line in Coconut source)
from prelude.Brick.Animation import startAnimation  #71 (line in Coconut source)
from prelude.Brick.Animation import startAnimationManager  #71 (line in Coconut source)
from prelude.Brick.Animation import stopAnimationManager  #71 (line in Coconut source)
from prelude.Brick.Animation import clipLength  #71 (line in Coconut source)
from prelude.Brick.BChan import BChan  #83 (line in Coconut source)
from prelude.Brick.BChan import newBChan  #83 (line in Coconut source)
from prelude.Brick.BChan import writeBChan  #83 (line in Coconut source)
from prelude.Brick.Focus import focusGetCurrent  #84 (line in Coconut source)
from prelude.Brick.Focus import focusNext  #84 (line in Coconut source)
from prelude.Brick.Focus import focusPrev  #84 (line in Coconut source)
from prelude.Brick.Focus import focusRing  #84 (line in Coconut source)
from prelude.Brick.Focus import focusSetCurrent  #84 (line in Coconut source)
from prelude.Brick.Forms import Form  #85 (line in Coconut source)
from prelude.Brick.Forms import allFieldsValid  #85 (line in Coconut source)
from prelude.Brick.Forms import checkboxField  #85 (line in Coconut source)
from prelude.Brick.Forms import editShowableField  #85 (line in Coconut source)
from prelude.Brick.Forms import editTextField  #85 (line in Coconut source)
from prelude.Brick.Forms import handleFormEvent  #85 (line in Coconut source)
from prelude.Brick.Forms import invalidFields  #85 (line in Coconut source)
from prelude.Brick.Forms import listField  #85 (line in Coconut source)
from prelude.Brick.Forms import newForm  #85 (line in Coconut source)
from prelude.Brick.Forms import radioField  #85 (line in Coconut source)
from prelude.Brick.Forms import renderForm  #85 (line in Coconut source)
from prelude.Brick.Forms import setFieldValid  #85 (line in Coconut source)
from prelude.Brick.Forms import updateFormState  #85 (line in Coconut source)
from prelude.Brick.Forms import _coconut_op_U40_U40_U3d  #100 (line in Coconut source)
from prelude.Brick.Keybindings import KeyDispatcher  #101 (line in Coconut source)
from prelude.Brick.Keybindings import BindingList  #101 (line in Coconut source)
from prelude.Brick.Keybindings import Unbound  #101 (line in Coconut source)
from prelude.Brick.Keybindings import ctrl  #101 (line in Coconut source)
from prelude.Brick.Keybindings import firstActiveBinding  #101 (line in Coconut source)
from prelude.Brick.Keybindings import fn  #101 (line in Coconut source)
from prelude.Brick.Keybindings import handleKey  #101 (line in Coconut source)
from prelude.Brick.Keybindings import keyDispatcher  #101 (line in Coconut source)
from prelude.Brick.Keybindings import keyEvents  #101 (line in Coconut source)
from prelude.Brick.Keybindings import keyEventMappings  #101 (line in Coconut source)
from prelude.Brick.Keybindings import keybindingMarkdownTable  #101 (line in Coconut source)
from prelude.Brick.Keybindings import keybindingTextTable  #101 (line in Coconut source)
from prelude.Brick.Keybindings import keybindingsFromIni  #101 (line in Coconut source)
from prelude.Brick.Keybindings import meta  #101 (line in Coconut source)
from prelude.Brick.Keybindings import newKeyConfig  #101 (line in Coconut source)
from prelude.Brick.Keybindings import onEvent  #101 (line in Coconut source)
from prelude.Brick.Keybindings import onKey  #101 (line in Coconut source)
from prelude.Brick.Keybindings import parseBinding  #101 (line in Coconut source)
from prelude.Brick.Keybindings import parseBindingList  #101 (line in Coconut source)
from prelude.Brick.Keybindings import ppBinding  #101 (line in Coconut source)
from prelude.Brick.Keybindings import shift  #101 (line in Coconut source)
from prelude.Brick.Keybindings import toBinding  #101 (line in Coconut source)
from prelude.Brick.Themes import loadCustomizations  #125 (line in Coconut source)
from prelude.Brick.Themes import newTheme  #125 (line in Coconut source)
from prelude.Brick.Themes import saveCustomizations  #125 (line in Coconut source)
from prelude.Brick.Themes import saveTheme  #125 (line in Coconut source)
from prelude.Brick.Themes import themeToAttrMap  #125 (line in Coconut source)
from prelude.Brick.Widgets.Border import border  #126 (line in Coconut source)
from prelude.Brick.Widgets.Border import borderWithLabel  #126 (line in Coconut source)
from prelude.Brick.Widgets.Border import hBorder  #126 (line in Coconut source)
from prelude.Brick.Widgets.Border import vBorder  #126 (line in Coconut source)
from prelude.Brick.Widgets.Border.Style import ascii  #127 (line in Coconut source)
from prelude.Brick.Widgets.Center import center  #128 (line in Coconut source)
from prelude.Brick.Widgets.Dialog import dialog  #129 (line in Coconut source)
from prelude.Brick.Widgets.Dialog import dialogSelection  #129 (line in Coconut source)
from prelude.Brick.Widgets.Dialog import handleDialogEvent  #129 (line in Coconut source)
from prelude.Brick.Widgets.Dialog import renderDialog  #129 (line in Coconut source)
from prelude.Brick.Widgets.Edit import editor  #130 (line in Coconut source)
from prelude.Brick.Widgets.Edit import getEditContents  #130 (line in Coconut source)
from prelude.Brick.Widgets.Edit import handleEditorEvent  #130 (line in Coconut source)
from prelude.Brick.Widgets.Edit import renderEditor  #130 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import fileBrowserCursor  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import fileBrowserIsSearching  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import fileBrowserSelection  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import fileExtensionMatch  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import handleFileBrowserEvent  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import newFileBrowser  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import prettyFileSize  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import renderFileBrowser  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import selectNonDirectories  #131 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import setFileBrowserEntryFilter  #131 (line in Coconut source)
from prelude.Brick.Widgets.List import List  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import handleListEvent  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import handleListEventVi  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import list_  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listFindBy  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listInsert  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listMoveBy  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listMoveTo  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listRemove  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listReplace  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listReverse  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listSelectedElement  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import listSelectedElementL  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import renderList  #143 (line in Coconut source)
from prelude.Brick.Widgets.List import setScrollWrap  #143 (line in Coconut source)
from prelude.Brick.Widgets.Menu import handleMenuEvent  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuEntry  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuEntryForAction  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuEntryForEvent  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuEntryForKey  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuSeparator  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuWithDispatcher  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import openMenu  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import renderMenu  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import setEnabledWith  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import simpleMenu  #147 (line in Coconut source)
from prelude.Brick.Widgets.Menu import submenu  #147 (line in Coconut source)
from prelude.Brick.Widgets.MenuBar import handleMenuBarEvent  #161 (line in Coconut source)
from prelude.Brick.Widgets.MenuBar import newMenuBar  #161 (line in Coconut source)
from prelude.Brick.Widgets.MenuBar import openMenuAtIndex  #161 (line in Coconut source)
from prelude.Brick.Widgets.MenuBar import renderMenuBar  #161 (line in Coconut source)
from prelude.Brick.Widgets.ProgressBar import progressBar  #162 (line in Coconut source)
from prelude.Brick.Widgets.Table import TableException  #163 (line in Coconut source)
from prelude.Brick.Widgets.Table import alignRight  #163 (line in Coconut source)
from prelude.Brick.Widgets.Table import columnBorders  #163 (line in Coconut source)
from prelude.Brick.Widgets.Table import renderTable  #163 (line in Coconut source)
from prelude.Brick.Widgets.Table import rowBorders  #163 (line in Coconut source)
from prelude.Brick.Widgets.Table import surroundingBorder  #163 (line in Coconut source)
from prelude.Brick.Widgets.Table import table  #163 (line in Coconut source)
from prelude.Control.Lens import over  #166 (line in Coconut source)
from prelude.Control.Lens import preview  #166 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #167 (line in Coconut source)
from prelude.Control.Lens.Setter import modifying  #168 (line in Coconut source)
from prelude.tests.brick_helpers import drawn  #169 (line in Coconut source)
from prelude.tests.brick_helpers import key  #169 (line in Coconut source)
from prelude.tests.brick_helpers import run_app  #169 (line in Coconut source)
from prelude.tests.brick_helpers import typed  #169 (line in Coconut source)
from prelude.tests.brick_helpers import with_events  #169 (line in Coconut source)
from prelude.Graphics.Vty import BLeft  #170 (line in Coconut source)
from prelude.Graphics.Vty import EvKey  #170 (line in Coconut source)
from prelude.Graphics.Vty import EvMouseDown  #170 (line in Coconut source)
from prelude.Graphics.Vty import Event  #170 (line in Coconut source)
from prelude.Graphics.Vty import KBS  #170 (line in Coconut source)
from prelude.Graphics.Vty import KBackTab  #170 (line in Coconut source)
from prelude.Graphics.Vty import KChar  #170 (line in Coconut source)
from prelude.Graphics.Vty import KDown  #170 (line in Coconut source)
from prelude.Graphics.Vty import KEnter  #170 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #170 (line in Coconut source)
from prelude.Graphics.Vty import KFun  #170 (line in Coconut source)
from prelude.Graphics.Vty import KLeft  #170 (line in Coconut source)
from prelude.Graphics.Vty import KRight  #170 (line in Coconut source)
from prelude.Graphics.Vty import KUp  #170 (line in Coconut source)
from prelude.Graphics.Vty import MCtrl  #170 (line in Coconut source)
from prelude.Graphics.Vty import MMeta  #170 (line in Coconut source)
from prelude.Graphics.Vty import black  #170 (line in Coconut source)
from prelude.Graphics.Vty import blue  #170 (line in Coconut source)
from prelude.Graphics.Vty import bold  #170 (line in Coconut source)
from prelude.Graphics.Vty import defAttr  #170 (line in Coconut source)
from prelude.Graphics.Vty import green  #170 (line in Coconut source)
from prelude.Graphics.Vty import red  #170 (line in Coconut source)
from prelude.Graphics.Vty import white  #170 (line in Coconut source)
from prelude.Graphics.Vty import withStyle  #170 (line in Coconut source)
from prelude.Graphics.Vty.PictureToSpans import displayOpsForPic  #196 (line in Coconut source)
from prelude.Graphics.Vty.Span import TextSpan  #197 (line in Coconut source)


# Drawing:


def test_boxes():  #203 (line in Coconut source)
    assert drawn(5, 3, (_coconut_op_U3c_U3d_U3e)((_coconut_op_U3c_U2b_U3e)(str_("ab"), str_("cd")), str_("e"))) == ["abcd", "e", ""]  #204 (line in Coconut source)
    assert drawn(6, 2, (_coconut_op_U3c_U3d_U3e)(padLeft(Max(), str_("ab")), padLeft(Pad(3), str_("x")))) == ["    ab", "   x"]  #205 (line in Coconut source)
    assert drawn(6, 3, (_coconut_op_U3c_U2b_U3e)(padAll(1, str_("ab")), str_("c"))) == ["    c", " ab", ""]  #206 (line in Coconut source)
# what's greedy shares what the rest leaves
    assert drawn(7, 1, hBox([fill("x"), str_("ab"), fill("y")])) == ["xxxabyy",]  #208 (line in Coconut source)
    assert drawn(6, 1, hLimitPercent(50, fill("x"))) == ["xxx",]  #209 (line in Coconut source)
    assert drawn(3, 2, emptyWidget) == ["", ""]  #210 (line in Coconut source)



def test_text():  #213 (line in Coconut source)
    assert drawn(8, 4, strWrap("the quick brown fox")) == ["the", "quick", "brown", "fox"]  #214 (line in Coconut source)
    assert drawn(9, 2, txtWrap("the quick fox")) == ["the quick", "fox"]  #215 (line in Coconut source)
    assert drawn(4, 1, txt("a界b")) == ["a界b",]  #216 (line in Coconut source)



def test_cropping():  #219 (line in Coconut source)
    word = (_coconut_op_U3c_U3d_U3e)(str_("hello"), str_("world"))  #220 (line in Coconut source)
    assert drawn(5, 2, cropLeftBy(2, word)) == ["llo", "rld"]  #221 (line in Coconut source)
    assert drawn(5, 2, cropBottomBy(1, word)) == ["hello", ""]  #222 (line in Coconut source)
    assert drawn(5, 1, vLimit(1, hLimit(3, word))) == ["hel",]  #223 (line in Coconut source)



def test_borders():  #226 (line in Coconut source)
    assert drawn(7, 3, border(str_("hello"))) == ["┌─────┐", "│hello│", "└─────┘"]  #227 (line in Coconut source)
    assert drawn(7, 3, withBorderStyle(ascii, border(str_("hello")))) == ["+-----+", "|hello|", "+-----+"]  #228 (line in Coconut source)
    assert drawn(20, 1, hBorder) == ["─" * 20,]  #229 (line in Coconut source)
    assert drawn(9, 3, center(str_("a"))) == ["", "    a", ""]  #230 (line in Coconut source)
    assert drawn(12, 3, borderWithLabel(str_("Hi"), hLimit(8, fill("x")))) == [  #231 (line in Coconut source)
        "┌───Hi───┐", "│xxxxxxxx│", "└────────┘"]  #232 (line in Coconut source)



def test_borders_join():  #236 (line in Coconut source)
    sides = hBox([str_("a"), vBorder, str_("b")])  #237 (line in Coconut source)
    assert drawn(5, 3, joinBorders(border(vLimit(1, sides)))) == ["┌─┬─┐", "│a│b│", "└─┴─┘"]  #238 (line in Coconut source)
    assert drawn(5, 3, border(vLimit(1, sides))) == ["┌───┐", "│a│b│", "└───┘"]  #239 (line in Coconut source)
    assert drawn(4, 4, joinBorders(border((_coconut_op_U3c_U3d_U3e)(hBorder, str_("x")))))[1] == "├──┤"  #240 (line in Coconut source)



def test_layers():  #243 (line in Coconut source)
    front = translateLayer(Location(1, 0), str_("X"))  #244 (line in Coconut source)
    assert drawn(3, 2, front, (_coconut_op_U3c_U3d_U3e)(str_("abc"), str_("def"))) == ["aXc", "def"]  #245 (line in Coconut source)



def test_viewports():  #248 (line in Coconut source)
    numbers = [str_(str(n)) for n in range(6)]  #249 (line in Coconut source)
    assert drawn(3, 3, viewport("v", Vertical(), vBox(numbers))) == ["0", "1", "2"]  #250 (line in Coconut source)
    shown = numbers[:4] + [visible(numbers[4]),] + numbers[5:]  #251 (line in Coconut source)
    assert drawn(3, 3, viewport("v", Vertical(), vBox(shown))) == ["2", "3", "4"]  #252 (line in Coconut source)
    assert drawn(3, 3, viewport("h", Horizontal(), hBox(shown)))[0] == "234"  #253 (line in Coconut source)
    assert drawn(3, 2, withVScrollBars(OnRight(), viewport("v", Vertical(), vBox(numbers[:4])))) == ["0 █", "1"]  #254 (line in Coconut source)
    with pytest.raises(Exception, match="more than once"):  #255 (line in Coconut source)
        drawn(3, 3, (_coconut_op_U3c_U3d_U3e)(viewport("v", Vertical(), str_("a")), viewport("v", Vertical(), str_("b"))))  #256 (line in Coconut source)



def test_attributes():  #259 (line in Coconut source)
    attrs = attrMap(  #260 (line in Coconut source)
        (on)(white, blue), [(attrName("a"), fg(red)), (attrName("a") + attrName("b"), (withStyle)(defAttr, bold))])  #261 (line in Coconut source)
    both = attrMapLookup(attrName("a") + attrName("b"), attrs)  #263 (line in Coconut source)
# what the more specific one doesn't say comes from the others
    assert both == (withStyle)(((on)(red, blue)), bold)  #265 (line in Coconut source)
    assert attrMapLookup(attrName("other"), attrs) == (on)(white, blue)  #266 (line in Coconut source)
    assert attrMapLookup(attrName("a"), forceAttrMap(fg(green))) == fg(green)  #267 (line in Coconut source)
    assert attrNameComponents(attrName("a") + attrName("b")) == ["a", "b"]  #268 (line in Coconut source)
    renamed = mapAttrName(attrName("a"), attrName("c"), attrs)  #269 (line in Coconut source)
    assert attrMapLookup(attrName("c"), renamed) == (on)(red, blue)  #270 (line in Coconut source)



def test_attributes_in_images():  #273 (line in Coconut source)
    attrs = attrMap(defAttr, [(attrName("a"), fg(red)),])  #274 (line in Coconut source)
    picture = renderWidget(Just(attrs), [(_coconut_op_U3c_U2b_U3e)(withAttr(attrName("a"), str_("x")), str_("y")),], (2, 1))  #275 (line in Coconut source)
    [row] = displayOpsForPic(picture, (2, 1))  #276 (line in Coconut source)
    assert [op.textSpanAttr for op in row if (isinstance)(op, TextSpan)] == [fg(red), defAttr]  #277 (line in Coconut source)



def test_progress_bar():  #280 (line in Coconut source)
    assert drawn(10, 1, progressBar("50%", 0.5)) == ["   50%",]  #281 (line in Coconut source)



def test_tables():  #284 (line in Coconut source)
    cells = [[str_("a"), str_("10")], [str_("bbb"), str_("9")]]  #285 (line in Coconut source)
    assert drawn(8, 5, renderTable(alignRight(1, table(cells)))) == [  #286 (line in Coconut source)
        "┌───┬──┐", "│a  │10│", "├───┼──┤", "│bbb│ 9│", "└───┴──┘"]  #287 (line in Coconut source)
    plain = surroundingBorder(False, rowBorders(False, columnBorders(False, table(cells))))  #289 (line in Coconut source)
    assert drawn(8, 2, renderTable(plain)) == ["a  10", "bbb9"]  #290 (line in Coconut source)
    with pytest.raises(TableException):  #291 (line in Coconut source)
        table([[str_("a"),], [str_("b"), str_("c")]])  #292 (line in Coconut source)
    with pytest.raises(TableException):  #293 (line in Coconut source)
        table([[fill("x"),],])  #294 (line in Coconut source)



def test_focus():  #297 (line in Coconut source)
    ring = focusRing(["a", "b", "c"])  #298 (line in Coconut source)
    assert (focusGetCurrent(ring), focusGetCurrent(focusNext(ring)), focusGetCurrent(focusPrev(ring))) == (  #299 (line in Coconut source)
        Just("a"), Just("b"), Just("c"))  #300 (line in Coconut source)
    assert focusGetCurrent(focusSetCurrent("b", ring)) == Just("b")  #302 (line in Coconut source)
    assert focusGetCurrent(focusSetCurrent("z", ring)) == Just("a")  #303 (line in Coconut source)


# Whole applications:



@_coconut_tco  #309 (line in Coconut source)
def app_of(draw: _coconut.typing.Callable[[T.Any], Widget[T.Any]], handle: _coconut.typing.Callable[[BrickEvent[T.Any, T.Any]], T.Any]) -> App[T.Any, T.Any, T.Any]:  #309 (line in Coconut source)
    """Escape ends it, and handle does everything else."""  #310 (line in Coconut source)
    return _coconut_tail_call_of(App)(  #311 (line in Coconut source)
        lambda state: [draw(state),],  #312 (line in Coconut source)
        lambda event: halt if event == VtyEvent(key(KEsc())) else handle(event).__fmap__(const(())),  #313 (line in Coconut source)
        appChooseCursor=showFirstCursor)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app_of)  #309 (line in Coconut source)


def of_keys(handle: _coconut.typing.Callable[[Event], T.Any]) -> _coconut.typing.Callable[[BrickEvent[T.Any, T.Any]], T.Any]:  #318 (line in Coconut source)
    return lambda event: handle(event.event) if (isinstance)(event, VtyEvent) else pure(())  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_keys)  #318 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def counting(event: Event) -> EventM[T.Any, int, Unit]:  #322 (line in Coconut source)
    _coconut_case_match_to_0 = event  #323 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #324 (line in Coconut source)
    if TYPE_CHECKING:  #324 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #324 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, EvKey):  #324 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #324 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #324 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_0[1]  #324 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_1, KChar)) and ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 0):  #324 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "+"):  #324 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #324 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #324 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("+"), ()) = modify((.+1))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #324 (line in Coconut source)
        return _coconut_tail_call_of(modify)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #324 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #325 (line in Coconut source)
        if TYPE_CHECKING:  #325 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #325 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, EvKey):  #325 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #325 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #325 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_temp_4[0]  #325 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_temp_4[1]  #325 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_5, KChar)) and ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 0):  #325 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == "-"):  #325 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #325 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #325 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("-"), ()) = modify((.-1))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #325 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #325 (line in Coconut source)
            return _coconut_tail_call_of(modify)((_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))  #325 (line in Coconut source)
    return continueWithoutRedraw  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counting)  #322 (line in Coconut source)


def test_a_counter():  #329 (line in Coconut source)
    assert run_app(app_of(lambda n: str_(str(n)), of_keys(counting)), 0, typed("+++-x+")) == 3  #330 (line in Coconut source)



def test_simple_app_ends_at_an_event():  #333 (line in Coconut source)
    assert run_app(App(const([str_("bye"),])), 7, [key("x"),]) == 7  #334 (line in Coconut source)



def test_lookups():  #337 (line in Coconut source)
    @do  #338 (line in Coconut source)
    async def handle(event: Event) -> EventM[T.Any, T.Any, Unit]:  #339 (line in Coconut source)
        found = await lookupViewport("v")  #340 (line in Coconut source)
        extent = await lookupExtent("e")  #341 (line in Coconut source)
        await viewportScroll("v").vScrollBy(2)  #342 (line in Coconut source)
        return modify((_coconut_complex_partial(_coconut.operator.add, {1: [(  #343 (line in Coconut source)
            found.__fmap__(lambda vp: (vp.vpTop, vp.vpSize, vp.vpContentSize)),  #344 (line in Coconut source)
            extent.__fmap__(lambda e: (e.extentUpperLeft, e.extentSize))),]}, 2, ())))  #345 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"Event": lambda: Event, "EventM": lambda: EventM, "T": lambda: T, "Unit": lambda: Unit})  #338 (line in Coconut source)


    rows = vBox([str_(str(n)) for n in range(9)])  #348 (line in Coconut source)
    draw = lambda _: (_coconut_op_U3c_U3d_U3e)(str_("top"), ((_coconut_op_U3c_U2b_U3e)(  #349 (line in Coconut source)
        str_(" "), reportExtent("e", hLimit(4, vLimit(3, viewport("v", Vertical(), rows)))))))  #350 (line in Coconut source)
    seen = run_app(app_of(draw, of_keys(handle)), [], typed("abc"))  #352 (line in Coconut source)
    extent = Just((Location(1, 1), (4, 3)))  #353 (line in Coconut source)
    assert seen == [(Just((top, (4, 3), (1, 9))), extent) for top in (0, 2, 4)]  #354 (line in Coconut source)



def test_clicks():  #357 (line in Coconut source)
    draw = lambda _: (_coconut_op_U3c_U2b_U3e)(str_("--"), clickable("button", str_("[ok]")))  #358 (line in Coconut source)
    clicks = run_app(app_of(draw, lambda event: modify((_coconut_complex_partial(_coconut.operator.add, {1: [event,]}, 2, ())))), [], [  #359 (line in Coconut source)
        EvMouseDown(3, 0, BLeft(), ()), EvMouseDown(0, 0, BLeft(), ())])  #360 (line in Coconut source)
    assert clicks == [  #362 (line in Coconut source)
        MouseDown("button", BLeft(), (), Location(1, 0)), VtyEvent(EvMouseDown(0, 0, BLeft(), ()))]  #363 (line in Coconut source)



def test_cache():  #367 (line in Coconut source)
    calls: T.List[int] = []  #368 (line in Coconut source)

    @_coconut_tco  #370 (line in Coconut source)
    def draw(n: int) -> Widget[T.Any]:  #370 (line in Coconut source)
        calls.append(n)  #371 (line in Coconut source)
        return _coconut_tail_call_of(cached)("c", str_(str(n)))  #372 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"int": lambda: int, "Widget": lambda: Widget, "T": lambda: T})  #370 (line in Coconut source)


    @_coconut_tco  #374 (line in Coconut source)
    def handle(event: Event) -> EventM[T.Any, int, Unit]:  #374 (line in Coconut source)
        if event == key("i"):  #375 (line in Coconut source)
            return invalidateCache  #375 (line in Coconut source)
        return _coconut_tail_call_of(modify)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #375 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"Event": lambda: Event, "EventM": lambda: EventM, "T": lambda: T, "int": lambda: int, "Unit": lambda: Unit})  #374 (line in Coconut source)


    assert run_app(app_of(draw, of_keys(handle)), 0, typed("aib")) == 2  #377 (line in Coconut source)
    assert calls == [0, 1, 1, 2]  #378 (line in Coconut source)



def test_events_from_elsewhere():  #381 (line in Coconut source)
    vty = unIO(with_events((10, 3), []))  #382 (line in Coconut source)
    events: BChan[int] = unIO(newBChan(10))  #383 (line in Coconut source)
    consume([unIO(writeBChan(events, n)) for n in range(4)])  #384 (line in Coconut source)

    @_coconut_tco  #386 (line in Coconut source)
    def handle(event: BrickEvent[T.Any, int]) -> EventM[T.Any, T.List[int], Unit]:  #386 (line in Coconut source)
        _coconut_case_match_to_1 = event  #387 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #388 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, AppEvent):  #388 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, AppEvent, 'AppEvent', 1)  # type: _coconut_matched_fields  #388 (line in Coconut source)
            if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_8[0] == 3):  #388 (line in Coconut source)
                _coconut_case_match_check_1 = True  #388 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #388 (line in Coconut source)
            return halt  #388 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #389 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #389 (line in Coconut source)
                n = _coconut_sentinel  #389 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AppEvent):  #389 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, AppEvent, 'AppEvent', 1)  # type: _coconut_matched_fields  #389 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #389 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_9[0]  #389 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #389 (line in Coconut source)
            if _coconut_case_match_check_1:  #389 (line in Coconut source)
                n = _coconut_match_set_name_n  #389 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #389 (line in Coconut source)
                return _coconut_tail_call_of(modify)((_coconut_complex_partial(_coconut.operator.add, {1: [n,]}, 2, ())))  #389 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #390 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"BrickEvent": lambda: BrickEvent, "T": lambda: T, "int": lambda: int, "EventM": lambda: EventM, "Unit": lambda: Unit})  #386 (line in Coconut source)


    seen, _ = unIO(customMainWithVty(vty, pure(vty), Just(events), App(const([]), handle), []))  #392 (line in Coconut source)
    assert seen == [0, 1, 2]  #393 (line in Coconut source)



def test_exceptions_get_out():  #396 (line in Coconut source)
    with pytest.raises(ZeroDivisionError):  #397 (line in Coconut source)
        run_app(app_of(const(emptyWidget), lambda _: modify(lambda n: n // 0)), 1, [key("x"),])  #398 (line in Coconut source)


# Lists:



@_coconut_tco  #404 (line in Coconut source)
def _keys_on(draw: _coconut.typing.Callable[[T.Any], Widget[T.Any]], handle: T.Any, state: T.Any, *keys: T.Any) -> T.Any:  #404 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(app_of(draw, of_keys(handle)), state, [k if (isinstance)(k, EvKey) else key(k) for k in keys])  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys_on)  #404 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _row(selected: bool, x: str) -> Widget[T.Any]:  #408 (line in Coconut source)
    return _coconut_tail_call_of(str_)(("*" if selected else " ") + x)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #408 (line in Coconut source)


_letters: List[str, str] = list_("letters", "abcdefgh", 1)  #411 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #411 (line in Coconut source)


def test_lists():  #414 (line in Coconut source)
    chosen = lambda entries: listSelectedElement(entries)  #415 (line in Coconut source)
    assert chosen(_letters) == Just((0, "a"))  #416 (line in Coconut source)
    assert chosen(list_("none", [], 1)) == nothing  #417 (line in Coconut source)
    assert chosen(listMoveBy(3, _letters)) == Just((3, "d"))  #418 (line in Coconut source)
    assert chosen(listMoveBy(-3, _letters)) == Just((0, "a"))  #419 (line in Coconut source)
    assert chosen(listMoveBy(-3, setScrollWrap(True, _letters))) == Just((5, "f"))  #420 (line in Coconut source)
    assert chosen(listMoveTo(-2, _letters)) == Just((6, "g"))  #421 (line in Coconut source)
    moved = listMoveTo(3, _letters)  #422 (line in Coconut source)
    assert chosen(listInsert(1, "z", moved)) == Just((4, "d"))  #423 (line in Coconut source)
    assert chosen(listInsert(5, "z", moved)) == Just((3, "d"))  #424 (line in Coconut source)
    assert chosen(listRemove(1, moved)) == Just((2, "d"))  #425 (line in Coconut source)
    assert chosen(listRemove(3, moved)) == Just((2, "c"))  #426 (line in Coconut source)
    assert chosen(listReverse(moved)) == Just((4, "d"))  #427 (line in Coconut source)
    assert chosen(listReplace("xy", Just(1), moved)) == Just((1, "y"))  #428 (line in Coconut source)
    assert chosen(listFindBy((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), moved)) == Just((1, "b"))  #429 (line in Coconut source)
    assert chosen(listFindBy((_coconut_complex_partial(_coconut.operator.eq, {1: "?"}, 2, ())), moved)) == Just((3, "d"))  #430 (line in Coconut source)
    assert chosen(over(listSelectedElementL, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), moved)) == Just((3, "D"))  #431 (line in Coconut source)
    assert (preview(listSelectedElementL, moved), preview(listSelectedElementL, list_("", [], 1))) == (  #432 (line in Coconut source)
        Just("d"), nothing)  #433 (line in Coconut source)



def test_lists_are_drawn():  #437 (line in Coconut source)
    assert drawn(4, 3, renderList(_row, True, listMoveTo(5, _letters))) == [" d", " e", "*f"]  #438 (line in Coconut source)
    assert drawn(4, 3, renderList(_row, True, _letters)) == ["*a", " b", " c"]  #439 (line in Coconut source)



def test_list_events():  #442 (line in Coconut source)
    draw = _coconut_partial(renderList, _row, True)  #443 (line in Coconut source)
    press = _coconut_partial(_keys_on, draw, handleListEvent, _letters)  #444 (line in Coconut source)
    assert (listSelectedElement)(press(KDown(), KDown(), KUp())) == Just((1, "b"))  #445 (line in Coconut source)
    vi = _coconut_partial(_keys_on, draw, _coconut_partial(handleListEventVi, const(pure(()))), _letters)  #446 (line in Coconut source)
    assert (listSelectedElement)(vi("G")) == Just((7, "h"))  #447 (line in Coconut source)
    assert (listSelectedElement)(vi("j", "j", "k")) == Just((1, "b"))  #448 (line in Coconut source)
    assert (listSelectedElement)(vi("G", "g")) == Just((0, "a"))  #449 (line in Coconut source)


# Editors:



@_coconut_tco  #455 (line in Coconut source)
def _write(text: str, *keys: T.Any) -> T.Any:  #455 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(  #456 (line in Coconut source)
        app_of(_coconut_lambda_partial(renderEditor, lambda lines: str_("\n".join(lines)), True), handleEditorEvent),  #457 (line in Coconut source)
        editor("e", nothing, text),  #458 (line in Coconut source)
        [k if (isinstance)(k, EvKey) else key(k) for k in keys])  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #455 (line in Coconut source)


def test_editors():  #463 (line in Coconut source)
    assert (getEditContents)(_write("", *"hi", KEnter(), *"you")) == ["hi", "you"]  #464 (line in Coconut source)
    assert (getEditContents)(_write("hello", KBS(), key("a", MCtrl()), "X")) == ["Xhell",]  #465 (line in Coconut source)
    assert (getEditContents)(_write("one two", key("b", MMeta()), key("k", MCtrl()))) == ["one ",]  #466 (line in Coconut source)
    assert drawn(5, 2, renderEditor(lambda lines: str_("\n".join(lines)), False, editor("e", nothing, "a\nb"))) == [  #467 (line in Coconut source)
        "a", "b"]  #468 (line in Coconut source)


# Dialogs:



def test_dialogs():  #475 (line in Coconut source)
    asked = dialog(Just(str_("Sure?")), Just(("yes", [("Yes", "yes", 1), ("No", "no", 2)])), 24)  #476 (line in Coconut source)
    show = lambda d: renderDialog(d, str_("Really?"))  #477 (line in Coconut source)
    assert dialogSelection(asked) == Just(("yes", 1))  #478 (line in Coconut source)
    press = _coconut_partial(_keys_on, show, handleDialogEvent, asked)  #479 (line in Coconut source)
    assert (dialogSelection)(press(KRight())) == Just(("no", 2))  #480 (line in Coconut source)
    assert (dialogSelection)(press("\t", "\t")) == Just(("yes", 1))  #481 (line in Coconut source)
    assert drawn(24, 4, show(asked))[0] == "┌─────────Sure?────────┐"  #482 (line in Coconut source)


# Forms:



class User(_coconut.typing.NamedTuple("User", [("name", 'str'), ("age", 'int'), ("member", 'bool'), ("color", 'str'), ("pet", 'Maybe[str]')])):  #488 (line in Coconut source)
    __slots__ = ()  #488 (line in Coconut source)
    _coconut_is_data = True  #488 (line in Coconut source)
    __match_args__ = ('name', 'age', 'member', 'color', 'pet')  #488 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #488 (line in Coconut source)
    def __eq__(self, other):  #488 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #488 (line in Coconut source)
    def __hash__(self):  #488 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #488 (line in Coconut source)
    if not TYPE_CHECKING:  #488 (line in Coconut source)
        name: str  #488 (line in Coconut source)
        age: int  #488 (line in Coconut source)
        member: bool  #488 (line in Coconut source)
        color: str  #488 (line in Coconut source)
        pet: Maybe[str]  #488 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #488 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #488 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #488 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #488 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #488 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, member, color, pet,) = _coconut.data_field_getters(5)  #488 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #488 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'member', 'color', 'pet'))  #488 (line in Coconut source)

_user = User("Ann", 30, True, "b", nothing)  #490 (line in Coconut source)


def _labelled(label: str) -> _coconut.typing.Callable[[Widget[T.Any]], Widget[T.Any]]:  #493 (line in Coconut source)
    return (_coconut_partial(_coconut_op_U3c_U2b_U3e, str_(label)))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled)  #493 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def _form(user: User) -> Form[User, T.Any, str]:  #496 (line in Coconut source)
    return _coconut_tail_call_of(newForm)([(_coconut_op_U40_U40_U3d)(  #496 (line in Coconut source)
        _labelled("Name: "), editTextField(field("name"), "name", Just(1))), (_coconut_op_U40_U40_U3d)(  #497 (line in Coconut source)
        _labelled("Age: "), editShowableField(field("age"), "age", int)),  #498 (line in Coconut source)
        checkboxField(field("member"), "member", "Is a member"),  #499 (line in Coconut source)
        radioField(field("color"), [("r", "red", "Red"), ("b", "blue", "Blue")]),  #500 (line in Coconut source)
        listField(const(["cat", "dog"]), field("pet"), _row, 1, "pet")],  #501 (line in Coconut source)
        user)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form)  #496 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def _fill(*events: T.Any) -> Form[User, T.Any, str]:  #505 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(  #505 (line in Coconut source)
        app_of(renderForm, handleFormEvent),  #506 (line in Coconut source)
        _form(_user),  #507 (line in Coconut source)
        [e if (isinstance)(e, (EvKey, EvMouseDown)) else key(e) for e in events])  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #505 (line in Coconut source)


def test_forms_are_drawn():  #512 (line in Coconut source)
    assert drawn(20, 7, renderForm(_form(_user))) == [  #513 (line in Coconut source)
        "Name: Ann", "Age: 30", "[X] Is a member", "[ ] Red", "[*] Blue", "*cat", " dog"]  #514 (line in Coconut source)



def test_forms():  #518 (line in Coconut source)
    assert _fill(*"a").formState == _user._replace(name="Anna")  #519 (line in Coconut source)
    assert _fill("\t", KBS(), "1").formState.age == 31  #520 (line in Coconut source)
    assert _fill("\t", "\t", " ").formState.member is False  #521 (line in Coconut source)
# the arrow keys go through a field's options
    assert _fill("\t", "\t", "\t", " ").formState.color == "r"  #523 (line in Coconut source)
    assert _fill("\t", "\t", "\t", KDown(), " ").formState.color == "b"  #524 (line in Coconut source)
    assert _fill(KBackTab(), KDown()).formState.pet == Just("dog")  #525 (line in Coconut source)
    assert _fill(EvMouseDown(1, 3, BLeft(), ())).formState.color == "r"  #526 (line in Coconut source)



def test_invalid_fields():  #529 (line in Coconut source)
    form = _fill("\t", "x")  #530 (line in Coconut source)
    assert (invalidFields(form), form.formState.age, allFieldsValid(form)) == (["age",], 30, False)  #531 (line in Coconut source)
    assert invalidFields(_form(_user)) == []  #532 (line in Coconut source)
    assert invalidFields(setFieldValid(False, "name", _form(_user))) == ["name",]  #533 (line in Coconut source)
    assert (allFieldsValid)(updateFormState(_user._replace(age=5), form))  #534 (line in Coconut source)


# Keys:


_events = keyEvents([("quit", 0), ("save", 1), ("help", 2)])  #539 (line in Coconut source)
_defaults = [(0, [ctrl("q"), toBinding(KEsc())]), (1, [ctrl("s"),]), (2, [])]  #540 (line in Coconut source)


def test_bindings():  #543 (line in Coconut source)
    assert parseBinding("C-x") == Right(ctrl("x"))  #544 (line in Coconut source)
    assert parseBinding("M-S-F5") == Right(meta(shift(KFun(5))))  #545 (line in Coconut source)
    assert parseBinding("f1") == Right(fn(1))  #546 (line in Coconut source)
    assert (isinstance)(parseBinding("nonsense"), Left)  #547 (line in Coconut source)
    assert parseBindingList("C-a, Up") == Right(BindingList([ctrl("a"), toBinding(KUp())]))  #548 (line in Coconut source)
    assert parseBindingList("unbound") == Right(Unbound())  #549 (line in Coconut source)
    keys = [ctrl("x"), meta("a"), shift(KFun(5)), toBinding(KEsc()), toBinding(" "), toBinding("-"), ctrl(KLeft())]  #550 (line in Coconut source)
    assert [parseBinding(ppBinding(b)) for b in keys] == [Right(b) for b in keys]  #551 (line in Coconut source)



def test_key_configs():  #554 (line in Coconut source)
    custom = keybindingsFromIni(_events, "keys", "[keys]\nquit = C-x\nhelp = f1, ?\nsave = unbound\n")  #555 (line in Coconut source)
    assert custom == Right(Just([  #556 (line in Coconut source)
        (0, BindingList([ctrl("x"),])), (1, Unbound()), (2, BindingList([fn(1), toBinding("?")]))]))  #557 (line in Coconut source)
    config = newKeyConfig(_events, _defaults, [(0, BindingList([ctrl("x"),])),])  #559 (line in Coconut source)
    assert [firstActiveBinding(config, event) for event in range(3)] == [Just(ctrl("x")), Just(ctrl("s")), nothing]  #560 (line in Coconut source)
    clash = newKeyConfig(_events, _defaults, [(2, BindingList([ctrl("s"),])),])  #561 (line in Coconut source)
    assert (ctrl("s"), frozenset({1, 2})) in keyEventMappings(clash)  #562 (line in Coconut source)



def test_key_dispatchers():  #565 (line in Coconut source)
    config = newKeyConfig(_events, _defaults, [])  #566 (line in Coconut source)
    handlers = [  #567 (line in Coconut source)
        onEvent(0, "Quit", modify((_coconut_complex_partial(_coconut.operator.add, {1: "q"}, 2, ())))),  #568 (line in Coconut source)
        onEvent(1, "Save", modify((_coconut_complex_partial(_coconut.operator.add, {1: "s"}, 2, ())))),  #569 (line in Coconut source)
        onKey(meta("x"), "Something else", modify((_coconut_complex_partial(_coconut.operator.add, {1: "x"}, 2, ()))))]  #570 (line in Coconut source)
    dispatcher: KeyDispatcher[int] = (either)(  #572 (line in Coconut source)
        lambda _: error("there are clashes"), ident,  #573 (line in Coconut source)
        keyDispatcher(config, handlers).__fmap__(ident))  #572 (line in Coconut source)
    handle = lambda event: handleKey(dispatcher, event.key, event.modifiers)  #575 (line in Coconut source)
    assert _keys_on(str_, handle, "", key("s", MCtrl()), key("x", MMeta()), key("q", MCtrl()), "z") == "sxq"  #576 (line in Coconut source)
    text = keybindingTextTable(config, [("Main", handlers),])  #577 (line in Coconut source)
    assert "C-q, Esc" in text and "Something else" in text  #578 (line in Coconut source)
    assert "| `C-s` | `save` | Save |" in keybindingMarkdownTable(config, [("Main", handlers),])  #579 (line in Coconut source)
    both = keyDispatcher(config, [*handlers, onKey(ctrl("s"), "Also save", pure(()))])  #580 (line in Coconut source)
    assert (isinstance)(both, Left)  #581 (line in Coconut source)


# Menus:



class App_(_coconut.typing.NamedTuple("App_", [("file", 'T.Any'), ("log", 'T.Tuple[str, ...]')])):  #587 (line in Coconut source)
    __slots__ = ()  #587 (line in Coconut source)
    _coconut_is_data = True  #587 (line in Coconut source)
    __match_args__ = ('file', 'log')  #587 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #587 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #587 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #587 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #587 (line in Coconut source)
    def __eq__(self, other):  #587 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #587 (line in Coconut source)
    def __hash__(self):  #587 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #587 (line in Coconut source)
    if not TYPE_CHECKING:  #587 (line in Coconut source)
        file: T.Any  #587 (line in Coconut source)
        log: T.Tuple[str, ...]  #587 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #587 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #587 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #587 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #587 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #587 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (file, log,) = _coconut.data_field_getters(2)  #587 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #587 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('file', 'log'))  #587 (line in Coconut source)

_log = lambda text: modifying(field("log"), (_coconut_complex_partial(_coconut.operator.add, {1: (text,)}, 2, ())))  #589 (line in Coconut source)

_file_menu = simpleMenu("File", lambda part: ("file", part), [  #591 (line in Coconut source)
    menuEntry("New", _log("new")),  #592 (line in Coconut source)
    setEnabledWith(lambda state: "new" in state.log, menuEntry("Save", _log("save"))),  #593 (line in Coconut source)
    menuSeparator,  #594 (line in Coconut source)
    submenu(  #595 (line in Coconut source)
        simpleMenu(  #596 (line in Coconut source)
            "Export", lambda part: ("export", part), [menuEntry("PDF", _log("pdf")), menuEntry("Text", _log("text"))]))])  #597 (line in Coconut source)


def test_menus_are_drawn():  #603 (line in Coconut source)
    assert drawn(20, 2, renderMenu(App_((), ()), _file_menu)) == ["File", ""]  #604 (line in Coconut source)
    assert drawn(20, 7, padLeft(Pad(1), renderMenu(App_((), ()), openMenu(_file_menu)))) == [  #605 (line in Coconut source)
        " File", "┌─────────────┐", "│ New         │", "│ Save        │", "├─────────────┤", "│ Export    > │",  #606 (line in Coconut source)
        "└─────────────┘"]  #607 (line in Coconut source)



@_coconut_tco  #611 (line in Coconut source)
def _with_menu(*events: T.Any) -> App_:  #611 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(  #611 (line in Coconut source)
        app_of(lambda state: renderMenu(state, state.file), _coconut_partial(handleMenuEvent, field("file"))),  #612 (line in Coconut source)
        App_(openMenu(_file_menu), ()),  #613 (line in Coconut source)
        [e if (isinstance)(e, (EvKey, EvMouseDown)) else key(e) for e in events],  #614 (line in Coconut source)
        size=(60, 20))  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_menu)  #611 (line in Coconut source)


def test_menus():  #619 (line in Coconut source)
    chosen = _with_menu(KDown(), KEnter())  #620 (line in Coconut source)
    assert (chosen.log, chosen.file.menuIsOpen) == (("new",), False)  #621 (line in Coconut source)
# it can't be saved yet
    assert _with_menu(KDown(), KDown(), KEnter()).log == ()  #623 (line in Coconut source)
    assert _with_menu(KDown(), KDown(), KDown(), KRight(), KDown(), KEnter()).log == ("text",)  #624 (line in Coconut source)
    assert _with_menu(EvMouseDown(2, 2, BLeft(), ())).log == ("new",)  #625 (line in Coconut source)



def test_menu_bars():  #628 (line in Coconut source)
    edit = simpleMenu("Edit", lambda part: ("edit", part), [menuEntry("Cut", _log("cut")),])  #629 (line in Coconut source)
    bar: T.Any = newMenuBar(T.cast(T.Any, [_file_menu, edit]))  #630 (line in Coconut source)
    draw = lambda state: renderMenuBar(state, state.file)  #631 (line in Coconut source)
    assert drawn(20, 1, draw(App_(bar, ())))[0].split() == ["File", "Edit"]  #632 (line in Coconut source)
    press = lambda *events: run_app(  #633 (line in Coconut source)
        app_of(draw, _coconut_partial(handleMenuBarEvent, field("file"))),  #634 (line in Coconut source)
        App_(openMenuAtIndex(0, bar), ()),  #635 (line in Coconut source)
        [e if (isinstance)(e, EvMouseDown) else key(e) for e in events],  #636 (line in Coconut source)
        size=(60, 20))  #637 (line in Coconut source)
    assert press(KRight(), KDown(), KEnter()).log == ("cut",)  #639 (line in Coconut source)
    assert press(KDown(), KEnter()).log == ("new",)  #640 (line in Coconut source)



def test_menus_with_keys():  #643 (line in Coconut source)
    config = newKeyConfig(_events, _defaults, [])  #644 (line in Coconut source)
    dispatcher: Either[T.Any, KeyDispatcher[int]] = keyDispatcher(  #645 (line in Coconut source)
        config, [onEvent(0, "Quit", _log("quit")), onEvent(1, "Save", _log("save"))])  #646 (line in Coconut source)
    made = menuWithDispatcher((either)(lambda _: error("there are clashes"), ident, dispatcher), "File", lambda part: ("file", part), [  #648 (line in Coconut source)
        menuEntryForEvent("Save", 1), menuEntryForKey("Quit", ctrl("q")), menuEntryForAction("Other", _log("other"))])  #649 (line in Coconut source)
    state = App_(openMenu(made), ())  #651 (line in Coconut source)
    assert drawn(20, 6, padLeft(Pad(1), renderMenu(state, openMenu(made))))[2] == "│ Save       C-s │"  #652 (line in Coconut source)
    draw = lambda s: renderMenu(s, s.file)  #653 (line in Coconut source)
    handle = _coconut_partial(handleMenuEvent, field("file"))  #654 (line in Coconut source)
    press = lambda *keys_: run_app(  #655 (line in Coconut source)
        app_of(draw, handle), state, [k if (isinstance)(k, EvKey) else key(k) for k in keys_]  #656 (line in Coconut source)
        ).log  #657 (line in Coconut source)
    assert press(KDown(), KEnter()) == ("save",)  #658 (line in Coconut source)
    assert press(KDown(), KDown(), KEnter()) == ("quit",)  #659 (line in Coconut source)
    assert press(KDown(), KDown(), KDown(), KEnter()) == ("other",)  #660 (line in Coconut source)
# a key works without choosing its entry
    assert press(key("s", MCtrl())) == ("save",)  #662 (line in Coconut source)



def test_suspending():  #665 (line in Coconut source)
    first = unIO(with_events((10, 3), [key("s"),]))  #666 (line in Coconut source)
    second = unIO(with_events((10, 3), [key("+"), key(KEsc())]))  #667 (line in Coconut source)

    @_coconut_tco  #669 (line in Coconut source)
    def handle(event: Event) -> EventM[T.Any, int, Unit]:  #669 (line in Coconut source)
        if event == key("s"):  #670 (line in Coconut source)
            return _coconut_tail_call_of(suspendAndResume)(IO(lambda: 10))  #670 (line in Coconut source)
        return _coconut_tail_call_of(counting)(event)  #670 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"Event": lambda: Event, "EventM": lambda: EventM, "T": lambda: T, "int": lambda: int, "Unit": lambda: Unit})  #669 (line in Coconut source)


    final, last = unIO(customMainWithVty(first, pure(second), nothing, app_of(lambda n: str_(str(n)), of_keys(handle)), 0))  #672 (line in Coconut source)
    assert (final, last is second) == (11, True)  #673 (line in Coconut source)


# Files:



def test_file_browser(tmp_path: T.Any):  #679 (line in Coconut source)
    (tmp_path / "docs").mkdir()  #680 (line in Coconut source)
    (tmp_path / "docs" / "inside.txt").write_text("x")  #681 (line in Coconut source)
    (tmp_path / "a.txt").write_text("a" * 1536)  #682 (line in Coconut source)
    (tmp_path / "b.py").write_text("b")  #683 (line in Coconut source)
    browser = unIO(newFileBrowser(selectNonDirectories, "files", Just(str(tmp_path))))  #684 (line in Coconut source)
    names = lambda b: [info.fileInfoFilename for info in b.fileBrowserEntries.listElements]  #685 (line in Coconut source)
    assert names(browser) == ["..", "docs", "a.txt", "b.py"]  #686 (line in Coconut source)
    assert names(setFileBrowserEntryFilter(Just(_coconut_partial(fileExtensionMatch, "txt")), browser)) == ["..", "docs", "a.txt"]  #687 (line in Coconut source)
    press = _coconut_partial(_keys_on, _coconut_partial(renderFileBrowser, True), handleFileBrowserEvent, browser)  #688 (line in Coconut source)
    selected = lambda b: [info.fileInfoFilename for info in fileBrowserSelection(b)]  #689 (line in Coconut source)
    assert selected(press(KDown(), KDown(), KEnter())) == ["a.txt",]  #690 (line in Coconut source)
    assert selected(press(KDown(), KDown(), " ", KDown(), " ")) == ["a.txt", "b.py"]  #691 (line in Coconut source)
    assert names(press(KDown(), KEnter())) == ["..", "inside.txt"]  #692 (line in Coconut source)
    assert names(press("/", "t", "x")) == ["a.txt",]  #693 (line in Coconut source)
    assert fileBrowserIsSearching(press("/", "t")) and not fileBrowserIsSearching(press("/", "t", key("c", MCtrl())))  #694 (line in Coconut source)
    at_file = press(KDown(), KDown())  #695 (line in Coconut source)
    assert "a.txt: file, 1.5K" in drawn(60, 8, renderFileBrowser(True, at_file))  #696 (line in Coconut source)
    assert fileBrowserCursor(at_file).__fmap__(((lambda _coconut_obj: _coconut_obj.fileInfoFilename) if TYPE_CHECKING else _coconut.operator.attrgetter("fileInfoFilename"))) == Just("a.txt")  #697 (line in Coconut source)
    assert [prettyFileSize(n) for n in (0, 1536, 3 * 2**30)] == ["0 bytes", "1.5K", "3.0G"]  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_browser)  #679 (line in Coconut source)


def test_file_browser_errors(tmp_path: T.Any):  #701 (line in Coconut source)
    browser = unIO(newFileBrowser(const(True), "files", Just(str(tmp_path / "missing"))))  #702 (line in Coconut source)
    assert (isinstance)(browser.fileBrowserException, Just)  #703 (line in Coconut source)


# Themes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_browser_errors)  #701 (line in Coconut source)


def test_themes(tmp_path: T.Any):  #709 (line in Coconut source)
    theme = newTheme((on)(white, blue), [(attrName("error"), fg(red)), (attrName("a") + attrName("b"), defAttr)])  #710 (line in Coconut source)
    path = str(tmp_path / "theme.ini")  #711 (line in Coconut source)
    (tmp_path / "theme.ini").write_text(  #712 (line in Coconut source)
        "[default]\ndefault.bg = black\n\n[other]\nerror.fg = brightGreen\na.b.style = [bold, underline]\n")  #713 (line in Coconut source)
    changed = (either)(error, ident, unIO(loadCustomizations(path, theme)))  #715 (line in Coconut source)
    attrs = themeToAttrMap(changed)  #716 (line in Coconut source)
    assert attrMapLookup(attrName("zzz"), attrs) == (on)(white, black)  #717 (line in Coconut source)
    assert "brightGreen" not in str(attrMapLookup(attrName("error"), attrs))  #718 (line in Coconut source)
# what was read is what's written
    unIO(saveCustomizations(path, changed))  #720 (line in Coconut source)
    assert unIO(loadCustomizations(path, theme)) == Right(changed)  #721 (line in Coconut source)
    unIO(saveTheme(path, theme))  #722 (line in Coconut source)
    assert unIO(loadCustomizations(path, theme)).__fmap__(themeToAttrMap) == Right(themeToAttrMap(theme))  #723 (line in Coconut source)
    (tmp_path / "theme.ini").write_text("[other]\nerror.fg = nonsense\n")  #724 (line in Coconut source)
    assert (isinstance)(unIO(loadCustomizations(path, theme)), Left)  #725 (line in Coconut source)


# Animations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_themes)  #709 (line in Coconut source)


def test_clips():  #731 (line in Coconut source)
    clip = newClip_([str_("a"), str_("b"), str_("c")])  #732 (line in Coconut source)
    frame = lambda n, c: drawn(1, 1, renderAnimation(const(str_("-")), (), Just(Animation(n, 1, c))))[0]  #733 (line in Coconut source)
    frames = lambda c: "".join((frame(n, c) for n in range(clipLength(c))))  #734 (line in Coconut source)
    assert (frames(clip), frames(reverseClip(clip)), frames(pingPongClip(clip))) == ("abc", "cba", "abcb")  #735 (line in Coconut source)
    assert drawn(1, 1, renderAnimation(const(str_("-")), (), nothing)) == ["-",]  #736 (line in Coconut source)



def test_animations():  #739 (line in Coconut source)
    events: BChan[T.Any] = unIO(newBChan(100))  #740 (line in Coconut source)
    manager = unIO(startAnimationManager(25, events, ident))  #741 (line in Coconut source)
    clip = newClip_([str_("a"), str_("b"), str_("c")])  #742 (line in Coconut source)

    class State(_coconut.typing.NamedTuple("State", [("clip", 'T.Any'), ("seen", 'T.Tuple[T.Any, ...]')])):  #744 (line in Coconut source)
        __slots__ = ()  #744 (line in Coconut source)
        _coconut_is_data = True  #744 (line in Coconut source)
        __match_args__ = ('clip', 'seen')  #744 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #744 (line in Coconut source)
        def __eq__(self, other):  #744 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #744 (line in Coconut source)
        def __hash__(self):  #744 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #744 (line in Coconut source)
        if not TYPE_CHECKING:  #744 (line in Coconut source)
            clip: T.Any  #744 (line in Coconut source)
            seen: T.Tuple[T.Any, ...]  #744 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #744 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #744 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #744 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #744 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #744 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (clip, seen,) = _coconut.data_field_getters(2)  #744 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #744 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T}, data_fields=('clip', 'seen'))  #744 (line in Coconut source)

    @do  #746 (line in Coconut source)
    async def handle(event: T.Any) -> EventM[T.Any, State, T.Any]:  #747 (line in Coconut source)
        _coconut_case_match_to_2 = event  #748 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #749 (line in Coconut source)
        if TYPE_CHECKING:  #749 (line in Coconut source)
            _coconut_match_set_name_change = _coconut_sentinel  #749 (line in Coconut source)
            change = _coconut_sentinel  #749 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, AppEvent):  #749 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_2, AppEvent, 'AppEvent', 1)  # type: _coconut_matched_fields  #749 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #749 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_temp_10[0]  #749 (line in Coconut source)
                _coconut_case_match_check_2 = True  #749 (line in Coconut source)
        if _coconut_case_match_check_2:  #749 (line in Coconut source)
            change = _coconut_match_set_name_change  #749 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #749 (line in Coconut source)
            await change  #750 (line in Coconut source)
            state: State = await get  #751 (line in Coconut source)
            index = state.clip.__fmap__(((lambda _coconut_obj: _coconut_obj.animationFrameIndex) if TYPE_CHECKING else _coconut.operator.attrgetter("animationFrameIndex")))  #752 (line in Coconut source)
            await modify(_coconut.operator.methodcaller("_replace", seen=state.seen + (index,)))  #753 (line in Coconut source)
            return halt if index == nothing else pure(())  #754 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #755 (line in Coconut source)
            return pure(())  #756 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"T": lambda: T, "EventM": lambda: EventM, "State": lambda: State})  #746 (line in Coconut source)


    app: App[T.Any, T.Any, T.Any] = App(  #758 (line in Coconut source)
        const([]), handle, appStartEvent=startAnimation(manager, clip, 30, Once(), field("clip")))  #759 (line in Coconut source)
    vty = unIO(with_events((5, 2), []))  #761 (line in Coconut source)
    final, _ = unIO(customMainWithVty(vty, pure(vty), Just(events), app, State(nothing, ())))  #762 (line in Coconut source)
    unIO(stopAnimationManager(manager))  #763 (line in Coconut source)
    seen = [x.x for x in final.seen if (isinstance)(x, Just)]  #764 (line in Coconut source)
    assert seen[0] == 0 and seen == sorted(seen) and final.seen[-1] == nothing  #765 (line in Coconut source)
