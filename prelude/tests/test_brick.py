#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa99bdf23

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_brick.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Brick."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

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
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.io import unIO  #21 (line in Coconut source)
from prelude.Brick import App  #22 (line in Coconut source)
from prelude.Brick import AppEvent  #22 (line in Coconut source)
from prelude.Brick import BrickEvent  #22 (line in Coconut source)
from prelude.Brick import EventM  #22 (line in Coconut source)
from prelude.Brick import Horizontal  #22 (line in Coconut source)
from prelude.Brick import Location  #22 (line in Coconut source)
from prelude.Brick import Max  #22 (line in Coconut source)
from prelude.Brick import MouseDown  #22 (line in Coconut source)
from prelude.Brick import OnRight  #22 (line in Coconut source)
from prelude.Brick import Pad  #22 (line in Coconut source)
from prelude.Brick import Vertical  #22 (line in Coconut source)
from prelude.Brick import VtyEvent  #22 (line in Coconut source)
from prelude.Brick import Widget  #22 (line in Coconut source)
from prelude.Brick import attrMap  #22 (line in Coconut source)
from prelude.Brick import attrMapLookup  #22 (line in Coconut source)
from prelude.Brick import attrName  #22 (line in Coconut source)
from prelude.Brick import attrNameComponents  #22 (line in Coconut source)
from prelude.Brick import cached  #22 (line in Coconut source)
from prelude.Brick import clickable  #22 (line in Coconut source)
from prelude.Brick import continueWithoutRedraw  #22 (line in Coconut source)
from prelude.Brick import cropBottomBy  #22 (line in Coconut source)
from prelude.Brick import cropLeftBy  #22 (line in Coconut source)
from prelude.Brick import customMainWithVty  #22 (line in Coconut source)
from prelude.Brick import emptyWidget  #22 (line in Coconut source)
from prelude.Brick import fg  #22 (line in Coconut source)
from prelude.Brick import fill  #22 (line in Coconut source)
from prelude.Brick import forceAttrMap  #22 (line in Coconut source)
from prelude.Brick import hBox  #22 (line in Coconut source)
from prelude.Brick import hLimit  #22 (line in Coconut source)
from prelude.Brick import hLimitPercent  #22 (line in Coconut source)
from prelude.Brick import halt  #22 (line in Coconut source)
from prelude.Brick import invalidateCache  #22 (line in Coconut source)
from prelude.Brick import joinBorders  #22 (line in Coconut source)
from prelude.Brick import lookupExtent  #22 (line in Coconut source)
from prelude.Brick import lookupViewport  #22 (line in Coconut source)
from prelude.Brick import mapAttrName  #22 (line in Coconut source)
from prelude.Brick import modify  #22 (line in Coconut source)
from prelude.Brick import on  #22 (line in Coconut source)
from prelude.Brick import padAll  #22 (line in Coconut source)
from prelude.Brick import padLeft  #22 (line in Coconut source)
from prelude.Brick import renderWidget  #22 (line in Coconut source)
from prelude.Brick import reportExtent  #22 (line in Coconut source)
from prelude.Brick import showFirstCursor  #22 (line in Coconut source)
from prelude.Brick import suspendAndResume  #22 (line in Coconut source)
from prelude.Brick import str_  #22 (line in Coconut source)
from prelude.Brick import strWrap  #22 (line in Coconut source)
from prelude.Brick import translateLayer  #22 (line in Coconut source)
from prelude.Brick import txt  #22 (line in Coconut source)
from prelude.Brick import txtWrap  #22 (line in Coconut source)
from prelude.Brick import vBox  #22 (line in Coconut source)
from prelude.Brick import vLimit  #22 (line in Coconut source)
from prelude.Brick import viewport  #22 (line in Coconut source)
from prelude.Brick import viewportScroll  #22 (line in Coconut source)
from prelude.Brick import visible  #22 (line in Coconut source)
from prelude.Brick import withAttr  #22 (line in Coconut source)
from prelude.Brick import withBorderStyle  #22 (line in Coconut source)
from prelude.Brick import withVScrollBars  #22 (line in Coconut source)
from prelude.Brick import get  #22 (line in Coconut source)
from prelude.Brick import _coconut_op_U3c_U2b_U3e  #82 (line in Coconut source)
from prelude.Brick import _coconut_op_U3c_U3d_U3e  #82 (line in Coconut source)
from prelude.Brick.Animation import Animation  #83 (line in Coconut source)
from prelude.Brick.Animation import Once  #83 (line in Coconut source)
from prelude.Brick.Animation import newClip_  #83 (line in Coconut source)
from prelude.Brick.Animation import pingPongClip  #83 (line in Coconut source)
from prelude.Brick.Animation import renderAnimation  #83 (line in Coconut source)
from prelude.Brick.Animation import reverseClip  #83 (line in Coconut source)
from prelude.Brick.Animation import startAnimation  #83 (line in Coconut source)
from prelude.Brick.Animation import startAnimationManager  #83 (line in Coconut source)
from prelude.Brick.Animation import stopAnimationManager  #83 (line in Coconut source)
from prelude.Brick.Animation import clipLength  #83 (line in Coconut source)
from prelude.Brick.BChan import BChan  #95 (line in Coconut source)
from prelude.Brick.BChan import newBChan  #95 (line in Coconut source)
from prelude.Brick.BChan import writeBChan  #95 (line in Coconut source)
from prelude.Brick.Focus import focusGetCurrent  #96 (line in Coconut source)
from prelude.Brick.Focus import focusNext  #96 (line in Coconut source)
from prelude.Brick.Focus import focusPrev  #96 (line in Coconut source)
from prelude.Brick.Focus import focusRing  #96 (line in Coconut source)
from prelude.Brick.Focus import focusSetCurrent  #96 (line in Coconut source)
from prelude.Brick.Forms import Form  #103 (line in Coconut source)
from prelude.Brick.Forms import allFieldsValid  #103 (line in Coconut source)
from prelude.Brick.Forms import checkboxField  #103 (line in Coconut source)
from prelude.Brick.Forms import editShowableField  #103 (line in Coconut source)
from prelude.Brick.Forms import editTextField  #103 (line in Coconut source)
from prelude.Brick.Forms import handleFormEvent  #103 (line in Coconut source)
from prelude.Brick.Forms import invalidFields  #103 (line in Coconut source)
from prelude.Brick.Forms import listField  #103 (line in Coconut source)
from prelude.Brick.Forms import newForm  #103 (line in Coconut source)
from prelude.Brick.Forms import radioField  #103 (line in Coconut source)
from prelude.Brick.Forms import renderForm  #103 (line in Coconut source)
from prelude.Brick.Forms import setFieldValid  #103 (line in Coconut source)
from prelude.Brick.Forms import updateFormState  #103 (line in Coconut source)
from prelude.Brick.Forms import _coconut_op_U40_U40_U3d  #118 (line in Coconut source)
from prelude.Brick.Keybindings import KeyDispatcher  #119 (line in Coconut source)
from prelude.Brick.Keybindings import BindingList  #119 (line in Coconut source)
from prelude.Brick.Keybindings import Unbound  #119 (line in Coconut source)
from prelude.Brick.Keybindings import ctrl  #119 (line in Coconut source)
from prelude.Brick.Keybindings import firstActiveBinding  #119 (line in Coconut source)
from prelude.Brick.Keybindings import fn  #119 (line in Coconut source)
from prelude.Brick.Keybindings import handleKey  #119 (line in Coconut source)
from prelude.Brick.Keybindings import keyDispatcher  #119 (line in Coconut source)
from prelude.Brick.Keybindings import keyEvents  #119 (line in Coconut source)
from prelude.Brick.Keybindings import keyEventMappings  #119 (line in Coconut source)
from prelude.Brick.Keybindings import keybindingMarkdownTable  #119 (line in Coconut source)
from prelude.Brick.Keybindings import keybindingTextTable  #119 (line in Coconut source)
from prelude.Brick.Keybindings import keybindingsFromIni  #119 (line in Coconut source)
from prelude.Brick.Keybindings import meta  #119 (line in Coconut source)
from prelude.Brick.Keybindings import newKeyConfig  #119 (line in Coconut source)
from prelude.Brick.Keybindings import onEvent  #119 (line in Coconut source)
from prelude.Brick.Keybindings import onKey  #119 (line in Coconut source)
from prelude.Brick.Keybindings import parseBinding  #119 (line in Coconut source)
from prelude.Brick.Keybindings import parseBindingList  #119 (line in Coconut source)
from prelude.Brick.Keybindings import ppBinding  #119 (line in Coconut source)
from prelude.Brick.Keybindings import shift  #119 (line in Coconut source)
from prelude.Brick.Keybindings import toBinding  #119 (line in Coconut source)
from prelude.Brick.Themes import loadCustomizations  #143 (line in Coconut source)
from prelude.Brick.Themes import newTheme  #143 (line in Coconut source)
from prelude.Brick.Themes import saveCustomizations  #143 (line in Coconut source)
from prelude.Brick.Themes import saveTheme  #143 (line in Coconut source)
from prelude.Brick.Themes import themeToAttrMap  #143 (line in Coconut source)
from prelude.Brick.Widgets.Border import border  #150 (line in Coconut source)
from prelude.Brick.Widgets.Border import borderWithLabel  #150 (line in Coconut source)
from prelude.Brick.Widgets.Border import hBorder  #150 (line in Coconut source)
from prelude.Brick.Widgets.Border import vBorder  #150 (line in Coconut source)
from prelude.Brick.Widgets.Border.Style import ascii  #151 (line in Coconut source)
from prelude.Brick.Widgets.Center import center  #152 (line in Coconut source)
from prelude.Brick.Widgets.Dialog import dialog  #153 (line in Coconut source)
from prelude.Brick.Widgets.Dialog import dialogSelection  #153 (line in Coconut source)
from prelude.Brick.Widgets.Dialog import handleDialogEvent  #153 (line in Coconut source)
from prelude.Brick.Widgets.Dialog import renderDialog  #153 (line in Coconut source)
from prelude.Brick.Widgets.Edit import editor  #159 (line in Coconut source)
from prelude.Brick.Widgets.Edit import getEditContents  #159 (line in Coconut source)
from prelude.Brick.Widgets.Edit import handleEditorEvent  #159 (line in Coconut source)
from prelude.Brick.Widgets.Edit import renderEditor  #159 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import fileBrowserCursor  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import fileBrowserIsSearching  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import fileBrowserSelection  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import fileExtensionMatch  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import handleFileBrowserEvent  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import newFileBrowser  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import prettyFileSize  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import renderFileBrowser  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import selectNonDirectories  #165 (line in Coconut source)
from prelude.Brick.Widgets.FileBrowser import setFileBrowserEntryFilter  #165 (line in Coconut source)
from prelude.Brick.Widgets.List import List  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import handleListEvent  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import handleListEventVi  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import list_  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listFindBy  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listInsert  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listMoveBy  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listMoveTo  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listRemove  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listReplace  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listReverse  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listSelectedElement  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import listSelectedElementL  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import renderList  #177 (line in Coconut source)
from prelude.Brick.Widgets.List import setScrollWrap  #177 (line in Coconut source)
from prelude.Brick.Widgets.Menu import handleMenuEvent  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuEntry  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuEntryForAction  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuEntryForEvent  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuEntryForKey  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuSeparator  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuWithDispatcher  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import openMenu  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import renderMenu  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import setEnabledWith  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import simpleMenu  #194 (line in Coconut source)
from prelude.Brick.Widgets.Menu import submenu  #194 (line in Coconut source)
from prelude.Brick.Widgets.MenuBar import handleMenuBarEvent  #208 (line in Coconut source)
from prelude.Brick.Widgets.MenuBar import newMenuBar  #208 (line in Coconut source)
from prelude.Brick.Widgets.MenuBar import openMenuAtIndex  #208 (line in Coconut source)
from prelude.Brick.Widgets.MenuBar import renderMenuBar  #208 (line in Coconut source)
from prelude.Brick.Widgets.ProgressBar import progressBar  #214 (line in Coconut source)
from prelude.Brick.Widgets.Table import TableException  #215 (line in Coconut source)
from prelude.Brick.Widgets.Table import alignRight  #215 (line in Coconut source)
from prelude.Brick.Widgets.Table import columnBorders  #215 (line in Coconut source)
from prelude.Brick.Widgets.Table import renderTable  #215 (line in Coconut source)
from prelude.Brick.Widgets.Table import rowBorders  #215 (line in Coconut source)
from prelude.Brick.Widgets.Table import surroundingBorder  #215 (line in Coconut source)
from prelude.Brick.Widgets.Table import table  #215 (line in Coconut source)
from prelude.Control.Lens import over  #224 (line in Coconut source)
from prelude.Control.Lens import preview  #224 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #225 (line in Coconut source)
from prelude.Control.Lens.Setter import modifying  #226 (line in Coconut source)
from prelude.tests.brick_helpers import drawn  #227 (line in Coconut source)
from prelude.tests.brick_helpers import key  #227 (line in Coconut source)
from prelude.tests.brick_helpers import run_app  #227 (line in Coconut source)
from prelude.tests.brick_helpers import typed  #227 (line in Coconut source)
from prelude.tests.brick_helpers import with_events  #227 (line in Coconut source)
from prelude.Graphics.Vty import BLeft  #228 (line in Coconut source)
from prelude.Graphics.Vty import EvKey  #228 (line in Coconut source)
from prelude.Graphics.Vty import EvMouseDown  #228 (line in Coconut source)
from prelude.Graphics.Vty import Event  #228 (line in Coconut source)
from prelude.Graphics.Vty import KBS  #228 (line in Coconut source)
from prelude.Graphics.Vty import KBackTab  #228 (line in Coconut source)
from prelude.Graphics.Vty import KChar  #228 (line in Coconut source)
from prelude.Graphics.Vty import KDown  #228 (line in Coconut source)
from prelude.Graphics.Vty import KEnter  #228 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #228 (line in Coconut source)
from prelude.Graphics.Vty import KFun  #228 (line in Coconut source)
from prelude.Graphics.Vty import KLeft  #228 (line in Coconut source)
from prelude.Graphics.Vty import KRight  #228 (line in Coconut source)
from prelude.Graphics.Vty import KUp  #228 (line in Coconut source)
from prelude.Graphics.Vty import MCtrl  #228 (line in Coconut source)
from prelude.Graphics.Vty import MMeta  #228 (line in Coconut source)
from prelude.Graphics.Vty import black  #228 (line in Coconut source)
from prelude.Graphics.Vty import blue  #228 (line in Coconut source)
from prelude.Graphics.Vty import bold  #228 (line in Coconut source)
from prelude.Graphics.Vty import defAttr  #228 (line in Coconut source)
from prelude.Graphics.Vty import green  #228 (line in Coconut source)
from prelude.Graphics.Vty import red  #228 (line in Coconut source)
from prelude.Graphics.Vty import white  #228 (line in Coconut source)
from prelude.Graphics.Vty import withStyle  #228 (line in Coconut source)
from prelude.Graphics.Vty.PictureToSpans import displayOpsForPic  #254 (line in Coconut source)
from prelude.Graphics.Vty.Span import TextSpan  #255 (line in Coconut source)


# Drawing:


def test_boxes():  #261 (line in Coconut source)
    assert drawn(5, 3, (_coconut_op_U3c_U3d_U3e)((_coconut_op_U3c_U2b_U3e)(str_("ab"), str_("cd")), str_("e"))) == ["abcd", "e", ""]  #262 (line in Coconut source)
    assert drawn(6, 2, (_coconut_op_U3c_U3d_U3e)(padLeft(Max(), str_("ab")), padLeft(Pad(3), str_("x")))) == [  #263 (line in Coconut source)
        "    ab", "   x"]  #264 (line in Coconut source)
    assert drawn(6, 3, (_coconut_op_U3c_U2b_U3e)(padAll(1, str_("ab")), str_("c"))) == ["    c", " ab", ""]  #266 (line in Coconut source)
    # what's greedy shares what the rest leaves
    assert drawn(7, 1, hBox([fill("x"), str_("ab"), fill("y")])) == ["xxxabyy",]  #268 (line in Coconut source)
    assert drawn(6, 1, hLimitPercent(50, fill("x"))) == ["xxx",]  #269 (line in Coconut source)
    assert drawn(3, 2, emptyWidget) == ["", ""]  #270 (line in Coconut source)



def test_text():  #273 (line in Coconut source)
    assert drawn(8, 4, strWrap("the quick brown fox")) == [  #274 (line in Coconut source)
        "the", "quick", "brown", "fox"]  #275 (line in Coconut source)
    assert drawn(9, 2, txtWrap("the quick fox")) == ["the quick", "fox"]  #277 (line in Coconut source)
    assert drawn(4, 1, txt("a界b")) == ["a界b",]  #278 (line in Coconut source)



def test_cropping():  #281 (line in Coconut source)
    word = (_coconut_op_U3c_U3d_U3e)(str_("hello"), str_("world"))  #282 (line in Coconut source)
    assert drawn(5, 2, cropLeftBy(2, word)) == ["llo", "rld"]  #283 (line in Coconut source)
    assert drawn(5, 2, cropBottomBy(1, word)) == ["hello", ""]  #284 (line in Coconut source)
    assert drawn(5, 1, vLimit(1, hLimit(3, word))) == ["hel",]  #285 (line in Coconut source)



def test_borders():  #288 (line in Coconut source)
    assert drawn(7, 3, border(str_("hello"))) == ["┌─────┐", "│hello│", "└─────┘"]  #289 (line in Coconut source)
    assert drawn(7, 3, withBorderStyle(ascii, border(str_("hello")))) == [  #290 (line in Coconut source)
        "+-----+", "|hello|", "+-----+"]  #291 (line in Coconut source)
    assert drawn(20, 1, hBorder) == ["─" * 20,]  #293 (line in Coconut source)
    assert drawn(9, 3, center(str_("a"))) == ["", "    a", ""]  #294 (line in Coconut source)
    assert drawn(12, 3, borderWithLabel(str_("Hi"), hLimit(8, fill("x")))) == [  #295 (line in Coconut source)
        "┌───Hi───┐", "│xxxxxxxx│", "└────────┘"]  #296 (line in Coconut source)



def test_borders_join():  #300 (line in Coconut source)
    sides = hBox([str_("a"), vBorder, str_("b")])  #301 (line in Coconut source)
    assert drawn(5, 3, joinBorders(border(vLimit(1, sides)))) == [  #302 (line in Coconut source)
        "┌─┬─┐", "│a│b│", "└─┴─┘"]  #303 (line in Coconut source)
    assert drawn(5, 3, border(vLimit(1, sides))) == ["┌───┐", "│a│b│", "└───┘"]  #305 (line in Coconut source)
    assert drawn(4, 4, joinBorders(border((_coconut_op_U3c_U3d_U3e)(hBorder, str_("x")))))[1] == "├──┤"  #306 (line in Coconut source)



def test_layers():  #309 (line in Coconut source)
    front = translateLayer(Location(1, 0), str_("X"))  #310 (line in Coconut source)
    assert drawn(3, 2, front, (_coconut_op_U3c_U3d_U3e)(str_("abc"), str_("def"))) == ["aXc", "def"]  #311 (line in Coconut source)



def test_viewports():  #314 (line in Coconut source)
    numbers = [str_(str(n)) for n in range(6)]  #315 (line in Coconut source)
    assert drawn(3, 3, viewport("v", Vertical(), vBox(numbers))) == ["0", "1", "2"]  #316 (line in Coconut source)
    shown = numbers[:4] + [visible(numbers[4]),] + numbers[5:]  #317 (line in Coconut source)
    assert drawn(3, 3, viewport("v", Vertical(), vBox(shown))) == ["2", "3", "4"]  #318 (line in Coconut source)
    assert drawn(3, 3, viewport("h", Horizontal(), hBox(shown)))[0] == "234"  #319 (line in Coconut source)
    assert (  #320 (line in Coconut source)
        drawn(  #321 (line in Coconut source)
            3,  #322 (line in Coconut source)
            2,  #323 (line in Coconut source)
            withVScrollBars(OnRight(), viewport("v", Vertical(), vBox(numbers[:4]))))  #324 (line in Coconut source)
        == ["0 █", "1"])  #326 (line in Coconut source)
    with pytest.raises(Exception, match="more than once"):  #328 (line in Coconut source)
        drawn(  #329 (line in Coconut source)
            3,  #330 (line in Coconut source)
            3, (_coconut_op_U3c_U3d_U3e)(  #331 (line in Coconut source)
            viewport("v", Vertical(), str_("a")), viewport(  #332 (line in Coconut source)
                "v", Vertical(), str_("b"))))  #333 (line in Coconut source)



def test_attributes():  #338 (line in Coconut source)
    attrs = attrMap(  #339 (line in Coconut source)
        (on)(white, blue), [  #340 (line in Coconut source)
            (attrName("a"), fg(red)),  #342 (line in Coconut source)
            (attrName("a") + attrName("b"), (withStyle)(defAttr, bold))])  #343 (line in Coconut source)
    both = attrMapLookup(attrName("a") + attrName("b"), attrs)  #346 (line in Coconut source)
    # what the more specific one doesn't say comes from the others
    assert both == (withStyle)(((on)(red, blue)), bold)  #348 (line in Coconut source)
    assert attrMapLookup(attrName("other"), attrs) == (on)(white, blue)  #349 (line in Coconut source)
    assert attrMapLookup(attrName("a"), forceAttrMap(fg(green))) == fg(green)  #350 (line in Coconut source)
    assert attrNameComponents(attrName("a") + attrName("b")) == ["a", "b"]  #351 (line in Coconut source)
    renamed = mapAttrName(attrName("a"), attrName("c"), attrs)  #352 (line in Coconut source)
    assert attrMapLookup(attrName("c"), renamed) == (on)(red, blue)  #353 (line in Coconut source)



def test_attributes_in_images():  #356 (line in Coconut source)
    attrs = attrMap(defAttr, [(attrName("a"), fg(red)),])  #357 (line in Coconut source)
    picture = renderWidget(  #358 (line in Coconut source)
        Just(attrs), [(_coconut_op_U3c_U2b_U3e)(withAttr(attrName("a"), str_("x")), str_("y")),], (2, 1))  #359 (line in Coconut source)
    [row] = displayOpsForPic(picture, (2, 1))  #361 (line in Coconut source)
    assert [op.textSpanAttr for op in row if (isinstance)(op, TextSpan)] == [  #362 (line in Coconut source)
        fg(red), defAttr]  #363 (line in Coconut source)



def test_progress_bar():  #367 (line in Coconut source)
    assert drawn(10, 1, progressBar("50%", 0.5)) == ["   50%",]  #368 (line in Coconut source)



def test_tables():  #371 (line in Coconut source)
    cells = [[str_("a"), str_("10")], [str_("bbb"), str_("9")]]  #372 (line in Coconut source)
    assert drawn(8, 5, renderTable(alignRight(1, table(cells)))) == [  #373 (line in Coconut source)
        "┌───┬──┐", "│a  │10│", "├───┼──┤", "│bbb│ 9│", "└───┴──┘"]  #374 (line in Coconut source)
    plain = surroundingBorder(  #376 (line in Coconut source)
        False, rowBorders(False, columnBorders(False, table(cells))))  #377 (line in Coconut source)
    assert drawn(8, 2, renderTable(plain)) == ["a  10", "bbb9"]  #379 (line in Coconut source)
    with pytest.raises(TableException):  #380 (line in Coconut source)
        table([[str_("a"),], [str_("b"), str_("c")]])  #381 (line in Coconut source)
    with pytest.raises(TableException):  #382 (line in Coconut source)
        table([[fill("x"),],])  #383 (line in Coconut source)



def test_focus():  #386 (line in Coconut source)
    ring = focusRing(["a", "b", "c"])  #387 (line in Coconut source)
    assert (focusGetCurrent(ring), focusGetCurrent(focusNext(ring)), focusGetCurrent(focusPrev(ring))) == (  #388 (line in Coconut source)
        Just("a"), Just("b"), Just("c"))  #389 (line in Coconut source)
    assert focusGetCurrent(focusSetCurrent("b", ring)) == Just("b")  #391 (line in Coconut source)
    assert focusGetCurrent(focusSetCurrent("z", ring)) == Just("a")  #392 (line in Coconut source)


# Whole applications:



@_coconut_tco  #398 (line in Coconut source)
def app_of(  #398 (line in Coconut source)
    draw: _coconut.typing.Callable[[T.Any], Widget[T.Any]],  #399 (line in Coconut source)
    handle: _coconut.typing.Callable[[BrickEvent[T.Any, T.Any]], T.Any]  #400 (line in Coconut source)
    ) -> App[T.Any, T.Any, T.Any]:  #401 (line in Coconut source)
    """Escape ends it, and handle does everything else."""  #402 (line in Coconut source)
    return _coconut_tail_call_of(App)(  #403 (line in Coconut source)
        lambda state: [draw(state),],  #404 (line in Coconut source)
        lambda event: halt if event == VtyEvent(key(KEsc())) else handle(event).__fmap__(  #405 (line in Coconut source)
            const(())),  #406 (line in Coconut source)
        appChooseCursor=showFirstCursor)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app_of)  #398 (line in Coconut source)


def of_keys(handle: _coconut.typing.Callable[[Event], T.Any]) -> _coconut.typing.Callable[[BrickEvent[T.Any, T.Any]], T.Any]:  #412 (line in Coconut source)
    return lambda event: handle(event.event) if (isinstance)(event, VtyEvent) else pure(())  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_keys)  #412 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def counting(event: Event) -> EventM[T.Any, int, Unit]:  #416 (line in Coconut source)
    _coconut_case_match_to_0 = event  #417 (line in Coconut source)
    if not TYPE_CHECKING:  #418 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #418 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #418 (line in Coconut source)
    if not TYPE_CHECKING:  #418 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))  #418 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #418 (line in Coconut source)
        if TYPE_CHECKING:  #418 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #418 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #418 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #418 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #418 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_0[0]  #418 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_0[1]  #418 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_2, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar))) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 0):  #418 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_2, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #418 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] == "+"):  #418 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #418 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #418 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("+"), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #418 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #418 (line in Coconut source)
        return _coconut_tail_call_of(modify)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #418 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #419 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #419 (line in Coconut source)
            if TYPE_CHECKING:  #419 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #419 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #419 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #419 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #419 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #419 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4[1]  #419 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_5 or _coconut.isinstance(_coconut_match_temp_5, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)))) and ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #419 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, KChar, 'KChar', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_5 else _coconut_match_temp_5  # type: _coconut_matched_fields  #419 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == "-"):  #419 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #419 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #419 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("-"), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #419 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #419 (line in Coconut source)
            return _coconut_tail_call_of(modify)((_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))  #419 (line in Coconut source)
    return continueWithoutRedraw  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counting)  #416 (line in Coconut source)


def test_a_counter():  #423 (line in Coconut source)
    assert run_app(app_of(lambda n: str_(str(n)), of_keys(counting)), 0, typed("+++-x+")) == 3  #424 (line in Coconut source)



def test_simple_app_ends_at_an_event():  #427 (line in Coconut source)
    assert run_app(App(const([str_("bye"),])), 7, [key("x"),]) == 7  #428 (line in Coconut source)



def test_lookups():  #431 (line in Coconut source)
    @do  #432 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Event": lambda: not TYPE_CHECKING and Event, "EventM": lambda: not TYPE_CHECKING and EventM, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #433 (line in Coconut source)
    async def handle(event: Event) -> EventM[T.Any, T.Any, Unit]:  #433 (line in Coconut source)
        found = await lookupViewport("v")  #434 (line in Coconut source)
        extent = await lookupExtent("e")  #435 (line in Coconut source)
        await viewportScroll("v").vScrollBy(2)  #436 (line in Coconut source)
        return modify((_coconut_complex_partial(_coconut.operator.add, {1: [(  #437 (line in Coconut source)
            found.__fmap__(lambda vp: (vp.vpTop, vp.vpSize, vp.vpContentSize)),  #438 (line in Coconut source)
            extent.__fmap__(lambda e: (e.extentUpperLeft, e.extentSize))),]}, 2, ())))  #439 (line in Coconut source)


    rows = vBox([str_(str(n)) for n in range(9)])  #442 (line in Coconut source)
    draw = lambda _: (_coconut_op_U3c_U3d_U3e)(str_("top"), ((_coconut_op_U3c_U2b_U3e)(  #443 (line in Coconut source)
        str_(" "),  #444 (line in Coconut source)
        reportExtent("e", hLimit(4, vLimit(3, viewport("v", Vertical(), rows)))))))  #445 (line in Coconut source)
    seen = run_app(app_of(draw, of_keys(handle)), [], typed("abc"))  #447 (line in Coconut source)
    extent = Just((Location(1, 1), (4, 3)))  #448 (line in Coconut source)
    assert seen == [(Just((top, (4, 3), (1, 9))), extent) for top in (0, 2, 4)]  #449 (line in Coconut source)



def test_clicks():  #452 (line in Coconut source)
    draw = lambda _: (_coconut_op_U3c_U2b_U3e)(str_("--"), clickable("button", str_("[ok]")))  #453 (line in Coconut source)
    clicks = run_app(app_of(draw, lambda event: modify((_coconut_complex_partial(_coconut.operator.add, {1: [event,]}, 2, ())))), [], [  #454 (line in Coconut source)
        EvMouseDown(3, 0, BLeft(), ()), EvMouseDown(0, 0, BLeft(), ())])  #455 (line in Coconut source)
    assert clicks == [  #457 (line in Coconut source)
        MouseDown("button", BLeft(), (), Location(1, 0)),  #458 (line in Coconut source)
        VtyEvent(EvMouseDown(0, 0, BLeft(), ()))]  #459 (line in Coconut source)



def test_cache():  #463 (line in Coconut source)
    calls: T.List[int] = []  #464 (line in Coconut source)

    @_coconut_tco  #466 (line in Coconut source)
    def draw(n: int) -> Widget[T.Any]:  #466 (line in Coconut source)
        calls.append(n)  # NOQA (what the test records)  #467 (line in Coconut source)
        return _coconut_tail_call_of(cached)("c", str_(str(n)))  #468 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"int": lambda: int, "Widget": lambda: Widget, "T": lambda: T})  #466 (line in Coconut source)


    @_coconut_tco  #470 (line in Coconut source)
    def handle(event: Event) -> EventM[T.Any, int, Unit]:  #470 (line in Coconut source)
        if event == key("i"):  #471 (line in Coconut source)
            return invalidateCache  #471 (line in Coconut source)
        return _coconut_tail_call_of(modify)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #471 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"Event": lambda: Event, "EventM": lambda: EventM, "T": lambda: T, "int": lambda: int, "Unit": lambda: Unit})  #470 (line in Coconut source)


    assert run_app(app_of(draw, of_keys(handle)), 0, typed("aib")) == 2  #473 (line in Coconut source)
    assert calls == [0, 1, 1, 2]  #474 (line in Coconut source)



def test_events_from_elsewhere():  #477 (line in Coconut source)
    vty = unIO(with_events((10, 3), []))  #478 (line in Coconut source)
    events: BChan[int] = unIO(newBChan(10))  #479 (line in Coconut source)
    consume([unIO(writeBChan(events, n)) for n in range(4)])  #480 (line in Coconut source)

    @_coconut_tco  #482 (line in Coconut source)
    def handle(event: BrickEvent[T.Any, int]) -> EventM[T.Any, T.List[int], Unit]:  #482 (line in Coconut source)
        _coconut_case_match_to_1 = event  #483 (line in Coconut source)
        if not TYPE_CHECKING:  #484 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_sentinel  #484 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #484 (line in Coconut source)
        if not TYPE_CHECKING:  #484 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_1, AppEvent if TYPE_CHECKING or _coconut_type(AppEvent) is _coconut_type else _coconut_checkable(AppEvent))  #484 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #484 (line in Coconut source)
            if TYPE_CHECKING:  #484 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #484 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, AppEvent if TYPE_CHECKING or _coconut_type(AppEvent) is _coconut_type else _coconut_checkable(AppEvent))):  #484 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, AppEvent, 'AppEvent', 1)  # type: _coconut_matched_fields  #484 (line in Coconut source)
                if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_8[0] == 3):  #484 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #484 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #484 (line in Coconut source)
            return halt  #484 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #485 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #485 (line in Coconut source)
                if TYPE_CHECKING:  #485 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #485 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut.unmatched  #485 (line in Coconut source)
                    n = _coconut.unmatched  #485 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, AppEvent if TYPE_CHECKING or _coconut_type(AppEvent) is _coconut_type else _coconut_checkable(AppEvent))):  #485 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, AppEvent, 'AppEvent', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #485 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #485 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_9[0]  #485 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #485 (line in Coconut source)
                if _coconut_case_match_check_1:  #485 (line in Coconut source)
                    n = _coconut_match_set_name_n  #485 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #485 (line in Coconut source)
                return _coconut_tail_call_of(modify)((_coconut_complex_partial(_coconut.operator.add, {1: [n,]}, 2, ())))  #485 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #486 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"BrickEvent": lambda: BrickEvent, "T": lambda: T, "int": lambda: int, "EventM": lambda: EventM, "Unit": lambda: Unit})  #482 (line in Coconut source)


    seen, _ = unIO(  #488 (line in Coconut source)
        customMainWithVty(vty, pure(vty), Just(events), App(const([]), handle), []))  #489 (line in Coconut source)
    assert seen == [0, 1, 2]  #491 (line in Coconut source)



def test_exceptions_get_out():  #494 (line in Coconut source)
    with pytest.raises(ZeroDivisionError):  #495 (line in Coconut source)
        run_app(app_of(const(emptyWidget), lambda _: modify(lambda n: n // 0)), 1, [key("x"),])  #496 (line in Coconut source)


# Lists:



@_coconut_tco  #502 (line in Coconut source)
def _keys_on(  #502 (line in Coconut source)
    draw: _coconut.typing.Callable[[T.Any], Widget[T.Any]],  #503 (line in Coconut source)
    handle: T.Any,  #504 (line in Coconut source)
    state: T.Any,  #505 (line in Coconut source)
    *keys: T.Any  #506 (line in Coconut source)
    ) -> T.Any:  #507 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(  #508 (line in Coconut source)
        app_of(draw, of_keys(handle)),  #509 (line in Coconut source)
        state,  #510 (line in Coconut source)
        [k if (isinstance)(k, EvKey) else key(k) for k in keys])  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys_on)  #502 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def _row(selected: bool, x: str) -> Widget[T.Any]:  #515 (line in Coconut source)
    return _coconut_tail_call_of(str_)(("*" if selected else " ") + x)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #515 (line in Coconut source)


_letters: List[str, str] = list_("letters", "abcdefgh", 1)  #518 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #518 (line in Coconut source)


def test_lists():  #521 (line in Coconut source)
    chosen = lambda entries: listSelectedElement(entries)  #522 (line in Coconut source)
    assert chosen(_letters) == Just((0, "a"))  #523 (line in Coconut source)
    assert chosen(list_("none", [], 1)) == nothing  #524 (line in Coconut source)
    assert chosen(listMoveBy(3, _letters)) == Just((3, "d"))  #525 (line in Coconut source)
    assert chosen(listMoveBy(-3, _letters)) == Just((0, "a"))  #526 (line in Coconut source)
    assert chosen(listMoveBy(-3, setScrollWrap(True, _letters))) == Just((5, "f"))  #527 (line in Coconut source)
    assert chosen(listMoveTo(-2, _letters)) == Just((6, "g"))  #528 (line in Coconut source)
    moved = listMoveTo(3, _letters)  #529 (line in Coconut source)
    assert chosen(listInsert(1, "z", moved)) == Just((4, "d"))  #530 (line in Coconut source)
    assert chosen(listInsert(5, "z", moved)) == Just((3, "d"))  #531 (line in Coconut source)
    assert chosen(listRemove(1, moved)) == Just((2, "d"))  #532 (line in Coconut source)
    assert chosen(listRemove(3, moved)) == Just((2, "c"))  #533 (line in Coconut source)
    assert chosen(listReverse(moved)) == Just((4, "d"))  #534 (line in Coconut source)
    assert chosen(listReplace("xy", Just(1), moved)) == Just((1, "y"))  #535 (line in Coconut source)
    assert chosen(listFindBy((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), moved)) == Just((1, "b"))  #536 (line in Coconut source)
    assert chosen(listFindBy((_coconut_complex_partial(_coconut.operator.eq, {1: "?"}, 2, ())), moved)) == Just((3, "d"))  #537 (line in Coconut source)
    assert chosen(over(listSelectedElementL, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), moved)) == Just((3, "D"))  #538 (line in Coconut source)
    assert (preview(listSelectedElementL, moved), preview(listSelectedElementL, list_("", [], 1))) == (  #539 (line in Coconut source)
        Just("d"), nothing)  #540 (line in Coconut source)



def test_lists_are_drawn():  #544 (line in Coconut source)
    assert drawn(4, 3, renderList(_row, True, listMoveTo(5, _letters))) == [  #545 (line in Coconut source)
        " d", " e", "*f"]  #546 (line in Coconut source)
    assert drawn(4, 3, renderList(_row, True, _letters)) == ["*a", " b", " c"]  #548 (line in Coconut source)



def test_list_events():  #551 (line in Coconut source)
    draw = _coconut_partial(renderList, _row, True)  #552 (line in Coconut source)
    press = _coconut_partial(_keys_on, draw, handleListEvent, _letters)  #553 (line in Coconut source)
    assert (listSelectedElement)(press(KDown(), KDown(), KUp())) == Just((1, "b"))  #554 (line in Coconut source)
    vi = _coconut_partial(_keys_on, draw, _coconut_partial(handleListEventVi, const(pure(()))), _letters)  #555 (line in Coconut source)
    assert (listSelectedElement)(vi("G")) == Just((7, "h"))  #556 (line in Coconut source)
    assert (listSelectedElement)(vi("j", "j", "k")) == Just((1, "b"))  #557 (line in Coconut source)
    assert (listSelectedElement)(vi("G", "g")) == Just((0, "a"))  #558 (line in Coconut source)


# Editors:



@_coconut_tco  #564 (line in Coconut source)
def _write(text: str, *keys: T.Any) -> T.Any:  #564 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(  #565 (line in Coconut source)
        app_of(_coconut_lambda_partial(renderEditor, lambda lines: str_("\n".join(lines)), True), handleEditorEvent),  #566 (line in Coconut source)
        editor("e", nothing, text),  #567 (line in Coconut source)
        [k if (isinstance)(k, EvKey) else key(k) for k in keys])  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #564 (line in Coconut source)


def test_editors():  #572 (line in Coconut source)
    assert (getEditContents)(_write("", *"hi", KEnter(), *"you")) == ["hi", "you"]  #573 (line in Coconut source)
    assert (getEditContents)(_write("hello", KBS(), key("a", MCtrl()), "X")) == ["Xhell",]  #574 (line in Coconut source)
    assert (  #575 (line in Coconut source)
        (getEditContents)(_write("one two", key("b", MMeta()), key("k", MCtrl())))  #576 (line in Coconut source)
        == ["one ",])  #577 (line in Coconut source)
    assert drawn(5, 2, renderEditor(lambda lines: str_("\n".join(lines)), False, editor("e", nothing, "a\nb"))) == [  #579 (line in Coconut source)
        "a", "b"]  #580 (line in Coconut source)


# Dialogs:



def test_dialogs():  #587 (line in Coconut source)
    asked = dialog(  #588 (line in Coconut source)
        Just(str_("Sure?")), Just(("yes", [("Yes", "yes", 1), ("No", "no", 2)])), 24)  #589 (line in Coconut source)
    show = lambda d: renderDialog(d, str_("Really?"))  #591 (line in Coconut source)
    assert dialogSelection(asked) == Just(("yes", 1))  #592 (line in Coconut source)
    press = _coconut_partial(_keys_on, show, handleDialogEvent, asked)  #593 (line in Coconut source)
    assert (dialogSelection)(press(KRight())) == Just(("no", 2))  #594 (line in Coconut source)
    assert (dialogSelection)(press("\t", "\t")) == Just(("yes", 1))  #595 (line in Coconut source)
    assert drawn(24, 4, show(asked))[0] == "┌─────────Sure?────────┐"  #596 (line in Coconut source)


# Forms:



class User(_coconut.NamedTuple("User", [("name", 'str'), ("age", 'int'), ("member", 'bool'), ("color", 'str'), ("pet", 'Maybe[str]')])):  #602 (line in Coconut source)
    __slots__ = ()  #602 (line in Coconut source)
    _coconut_is_data = True  #602 (line in Coconut source)
    __match_args__ = ('name', 'age', 'member', 'color', 'pet')  #602 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #602 (line in Coconut source)
    def __eq__(self, other):  #602 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #602 (line in Coconut source)
    def __hash__(self):  #602 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #602 (line in Coconut source)
    if not TYPE_CHECKING:  #602 (line in Coconut source)
        name: str  #602 (line in Coconut source)
        age: int  #602 (line in Coconut source)
        member: bool  #602 (line in Coconut source)
        color: str  #602 (line in Coconut source)
        pet: Maybe[str]  #602 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #602 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #602 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #602 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #602 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #602 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, member, color, pet,) = _coconut.data_field_getters(5)  #602 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #602 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'member', 'color', 'pet'))  #602 (line in Coconut source)

_user = User("Ann", 30, True, "b", nothing)  #604 (line in Coconut source)


def _labelled(label: str) -> _coconut.typing.Callable[[Widget[T.Any]], Widget[T.Any]]:  #607 (line in Coconut source)
    return (_coconut_partial(_coconut_op_U3c_U2b_U3e, str_(label)))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled)  #607 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _form(user: User) -> Form[User, T.Any, str]:  #610 (line in Coconut source)
    return _coconut_tail_call_of(newForm)([(_coconut_op_U40_U40_U3d)(  #610 (line in Coconut source)
        _labelled("Name: "), editTextField(field("name"), "name", Just(1))), (_coconut_op_U40_U40_U3d)(  #611 (line in Coconut source)
        _labelled("Age: "), editShowableField(field("age"), "age", int)),  #612 (line in Coconut source)
        checkboxField(field("member"), "member", "Is a member"),  #613 (line in Coconut source)
        radioField(field("color"), [("r", "red", "Red"), ("b", "blue", "Blue")]),  #614 (line in Coconut source)
        listField(const(["cat", "dog"]), field("pet"), _row, 1, "pet")],  #615 (line in Coconut source)
        user)  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form)  #610 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def _fill(*events: T.Any) -> Form[User, T.Any, str]:  #619 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(  #619 (line in Coconut source)
        app_of(renderForm, handleFormEvent),  #620 (line in Coconut source)
        _form(_user),  #621 (line in Coconut source)
        [e if (isinstance)(e, (EvKey, EvMouseDown)) else key(e) for e in events])  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #619 (line in Coconut source)


def test_forms_are_drawn():  #626 (line in Coconut source)
    assert drawn(20, 7, renderForm(_form(_user))) == [  #627 (line in Coconut source)
        "Name: Ann", "Age: 30", "[X] Is a member", "[ ] Red", "[*] Blue", "*cat", " dog"]  #628 (line in Coconut source)



def test_forms():  #632 (line in Coconut source)
    assert _fill(*"a").formState == _user._replace(name="Anna")  #633 (line in Coconut source)
    assert _fill("\t", KBS(), "1").formState.age == 31  #634 (line in Coconut source)
    assert _fill("\t", "\t", " ").formState.member is False  #635 (line in Coconut source)
    # the arrow keys go through a field's options
    assert _fill("\t", "\t", "\t", " ").formState.color == "r"  #637 (line in Coconut source)
    assert _fill("\t", "\t", "\t", KDown(), " ").formState.color == "b"  #638 (line in Coconut source)
    assert _fill(KBackTab(), KDown()).formState.pet == Just("dog")  #639 (line in Coconut source)
    assert _fill(EvMouseDown(1, 3, BLeft(), ())).formState.color == "r"  #640 (line in Coconut source)



def test_invalid_fields():  #643 (line in Coconut source)
    form = _fill("\t", "x")  #644 (line in Coconut source)
    assert (invalidFields(form), form.formState.age, allFieldsValid(form)) == (  #645 (line in Coconut source)
        ["age",], 30, False)  #646 (line in Coconut source)
    assert invalidFields(_form(_user)) == []  #648 (line in Coconut source)
    assert invalidFields(setFieldValid(False, "name", _form(_user))) == ["name",]  #649 (line in Coconut source)
    assert (allFieldsValid)(updateFormState(_user._replace(age=5), form))  #650 (line in Coconut source)


# Keys:


_events = keyEvents([("quit", 0), ("save", 1), ("help", 2)])  #655 (line in Coconut source)
_defaults = [(0, [ctrl("q"), toBinding(KEsc())]), (1, [ctrl("s"),]), (2, [])]  #656 (line in Coconut source)


def test_bindings():  #659 (line in Coconut source)
    assert parseBinding("C-x") == Right(ctrl("x"))  #660 (line in Coconut source)
    assert parseBinding("M-S-F5") == Right(meta(shift(KFun(5))))  #661 (line in Coconut source)
    assert parseBinding("f1") == Right(fn(1))  #662 (line in Coconut source)
    assert (isinstance)(parseBinding("nonsense"), Left)  #663 (line in Coconut source)
    assert parseBindingList("C-a, Up") == Right(  #664 (line in Coconut source)
        BindingList([ctrl("a"), toBinding(KUp())]))  #665 (line in Coconut source)
    assert parseBindingList("unbound") == Right(Unbound())  #667 (line in Coconut source)
    keys = [  #668 (line in Coconut source)
        ctrl("x"),  #669 (line in Coconut source)
        meta("a"),  #670 (line in Coconut source)
        shift(KFun(5)),  #671 (line in Coconut source)
        toBinding(KEsc()),  #672 (line in Coconut source)
        toBinding(" "),  #673 (line in Coconut source)
        toBinding("-"),  #674 (line in Coconut source)
        ctrl(KLeft())]  #675 (line in Coconut source)
    assert [parseBinding(ppBinding(b)) for b in keys] == [Right(b) for b in keys]  #677 (line in Coconut source)



def test_key_configs():  #680 (line in Coconut source)
    custom = keybindingsFromIni(  #681 (line in Coconut source)
        _events, "keys", "[keys]\nquit = C-x\nhelp = f1, ?\nsave = unbound\n")  #682 (line in Coconut source)
    assert custom == Right(Just([  #684 (line in Coconut source)
        (0, BindingList([ctrl("x"),])),  #685 (line in Coconut source)
        (1, Unbound()),  #686 (line in Coconut source)
        (2, BindingList([fn(1), toBinding("?")]))]))  #687 (line in Coconut source)
    config = newKeyConfig(_events, _defaults, [(0, BindingList([ctrl("x"),])),])  #689 (line in Coconut source)
    assert [firstActiveBinding(config, event) for event in range(3)] == [  #690 (line in Coconut source)
        Just(ctrl("x")), Just(ctrl("s")), nothing]  #691 (line in Coconut source)
    clash = newKeyConfig(_events, _defaults, [(2, BindingList([ctrl("s"),])),])  #693 (line in Coconut source)
    assert (ctrl("s"), frozenset({1, 2})) in keyEventMappings(clash)  #694 (line in Coconut source)



def test_key_dispatchers():  #697 (line in Coconut source)
    config = newKeyConfig(_events, _defaults, [])  #698 (line in Coconut source)
    handlers = [  #699 (line in Coconut source)
        onEvent(0, "Quit", modify((_coconut_complex_partial(_coconut.operator.add, {1: "q"}, 2, ())))),  #700 (line in Coconut source)
        onEvent(1, "Save", modify((_coconut_complex_partial(_coconut.operator.add, {1: "s"}, 2, ())))),  #701 (line in Coconut source)
        onKey(meta("x"), "Something else", modify((_coconut_complex_partial(_coconut.operator.add, {1: "x"}, 2, ()))))]  #702 (line in Coconut source)
    dispatcher: KeyDispatcher[int] = (either)(  #704 (line in Coconut source)
        lambda _: error("there are clashes"), ident,  #705 (line in Coconut source)
        keyDispatcher(config, handlers).__fmap__(ident))  #704 (line in Coconut source)
    handle = lambda event: handleKey(dispatcher, event.key, event.modifiers)  #707 (line in Coconut source)
    assert (  #708 (line in Coconut source)
        _keys_on(  #709 (line in Coconut source)
            str_,  #710 (line in Coconut source)
            handle,  #711 (line in Coconut source)
            "",  #712 (line in Coconut source)
            key("s", MCtrl()),  #713 (line in Coconut source)
            key("x", MMeta()),  #714 (line in Coconut source)
            key("q", MCtrl()),  #715 (line in Coconut source)
            "z")  #716 (line in Coconut source)
        == "sxq")  #718 (line in Coconut source)
    text = keybindingTextTable(config, [("Main", handlers),])  #720 (line in Coconut source)
    assert "C-q, Esc" in text and "Something else" in text  #721 (line in Coconut source)
    assert "| `C-s` | `save` | Save |" in keybindingMarkdownTable(  #722 (line in Coconut source)
        config, [("Main", handlers),])  #723 (line in Coconut source)
    both = keyDispatcher(config, [*handlers, onKey(ctrl("s"), "Also save", pure(()))])  #725 (line in Coconut source)
    assert (isinstance)(both, Left)  #726 (line in Coconut source)


# Menus:



class App_(_coconut.NamedTuple("App_", [("file", 'T.Any'), ("log", 'T.Tuple[str, ...]')])):  #732 (line in Coconut source)
    __slots__ = ()  #732 (line in Coconut source)
    _coconut_is_data = True  #732 (line in Coconut source)
    __match_args__ = ('file', 'log')  #732 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #732 (line in Coconut source)
    def __eq__(self, other):  #732 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #732 (line in Coconut source)
    def __hash__(self):  #732 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #732 (line in Coconut source)
    if not TYPE_CHECKING:  #732 (line in Coconut source)
        file: T.Any  #732 (line in Coconut source)
        log: T.Tuple[str, ...]  #732 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #732 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #732 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #732 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #732 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #732 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (file, log,) = _coconut.data_field_getters(2)  #732 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #732 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('file', 'log'))  #732 (line in Coconut source)

_log = lambda text: modifying(field("log"), (_coconut_complex_partial(_coconut.operator.add, {1: (text,)}, 2, ())))  #734 (line in Coconut source)

_file_menu = simpleMenu("File", lambda part: ("file", part), [  #736 (line in Coconut source)
    menuEntry("New", _log("new")),  #737 (line in Coconut source)
    setEnabledWith(lambda state: "new" in state.log, menuEntry("Save", _log("save"))),  #738 (line in Coconut source)
    menuSeparator,  #739 (line in Coconut source)
    submenu(  #740 (line in Coconut source)
        simpleMenu(  #741 (line in Coconut source)
            "Export",  #742 (line in Coconut source)
            lambda part: ("export", part),  #743 (line in Coconut source)
            [menuEntry("PDF", _log("pdf")), menuEntry("Text", _log("text"))]))])  #744 (line in Coconut source)


def test_menus_are_drawn():  #750 (line in Coconut source)
    assert drawn(20, 2, renderMenu(App_((), ()), _file_menu)) == ["File", ""]  #751 (line in Coconut source)
    assert drawn(20, 7, padLeft(Pad(1), renderMenu(App_((), ()), openMenu(_file_menu)))) == [  #752 (line in Coconut source)
        " File",  #753 (line in Coconut source)
        "┌─────────────┐",  #754 (line in Coconut source)
        "│ New         │",  #755 (line in Coconut source)
        "│ Save        │",  #756 (line in Coconut source)
        "├─────────────┤",  #757 (line in Coconut source)
        "│ Export    > │",  #758 (line in Coconut source)
        "└─────────────┘"]  #759 (line in Coconut source)



@_coconut_tco  #763 (line in Coconut source)
def _with_menu(*events: T.Any) -> App_:  #763 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(  #763 (line in Coconut source)
        app_of(lambda state: renderMenu(state, state.file), _coconut_partial(handleMenuEvent, field("file"))),  #764 (line in Coconut source)
        App_(openMenu(_file_menu), ()),  #765 (line in Coconut source)
        [e if (isinstance)(e, (EvKey, EvMouseDown)) else key(e) for e in events],  #766 (line in Coconut source)
        size=(60, 20))  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_menu)  #763 (line in Coconut source)


def test_menus():  #771 (line in Coconut source)
    chosen = _with_menu(KDown(), KEnter())  #772 (line in Coconut source)
    assert (chosen.log, chosen.file.menuIsOpen) == (("new",), False)  #773 (line in Coconut source)
    # it can't be saved yet
    assert _with_menu(KDown(), KDown(), KEnter()).log == ()  #775 (line in Coconut source)
    assert _with_menu(KDown(), KDown(), KDown(), KRight(), KDown(), KEnter()).log == (  #776 (line in Coconut source)
        "text",)  #777 (line in Coconut source)
    assert _with_menu(EvMouseDown(2, 2, BLeft(), ())).log == ("new",)  #779 (line in Coconut source)



def test_menu_bars():  #782 (line in Coconut source)
    edit = simpleMenu("Edit", lambda part: ("edit", part), [menuEntry("Cut", _log("cut")),])  #783 (line in Coconut source)
    bar: T.Any = newMenuBar(T.cast(T.Any, [_file_menu, edit]))  #784 (line in Coconut source)
    draw = lambda state: renderMenuBar(state, state.file)  #785 (line in Coconut source)
    assert drawn(20, 1, draw(App_(bar, ())))[0].split() == ["File", "Edit"]  #786 (line in Coconut source)
    press = lambda *events: run_app(  #787 (line in Coconut source)
        app_of(draw, _coconut_partial(handleMenuBarEvent, field("file"))),  #788 (line in Coconut source)
        App_(openMenuAtIndex(0, bar), ()),  #789 (line in Coconut source)
        [e if (isinstance)(e, EvMouseDown) else key(e) for e in events],  #790 (line in Coconut source)
        size=(60, 20))  #791 (line in Coconut source)
    assert press(KRight(), KDown(), KEnter()).log == ("cut",)  #793 (line in Coconut source)
    assert press(KDown(), KEnter()).log == ("new",)  #794 (line in Coconut source)



def test_menus_with_keys():  #797 (line in Coconut source)
    config = newKeyConfig(_events, _defaults, [])  #798 (line in Coconut source)
    dispatcher: Either[T.Any, KeyDispatcher[int]] = keyDispatcher(  #799 (line in Coconut source)
        config, [onEvent(0, "Quit", _log("quit")), onEvent(1, "Save", _log("save"))])  #800 (line in Coconut source)
    made = menuWithDispatcher((either)(lambda _: error("there are clashes"), ident, dispatcher), "File", lambda part: ("file", part), [  #802 (line in Coconut source)
        menuEntryForEvent("Save", 1),  #803 (line in Coconut source)
        menuEntryForKey("Quit", ctrl("q")),  #804 (line in Coconut source)
        menuEntryForAction("Other", _log("other"))])  #805 (line in Coconut source)
    state = App_(openMenu(made), ())  #807 (line in Coconut source)
    assert (  #808 (line in Coconut source)
        drawn(20, 6, padLeft(Pad(1), renderMenu(state, openMenu(made))))[2]  #809 (line in Coconut source)
        == "│ Save       C-s │")  #810 (line in Coconut source)
    draw = lambda s: renderMenu(s, s.file)  #812 (line in Coconut source)
    handle = _coconut_partial(handleMenuEvent, field("file"))  #813 (line in Coconut source)
    press = lambda *keys_: run_app(  #814 (line in Coconut source)
        app_of(draw, handle),  #815 (line in Coconut source)
        state,  #816 (line in Coconut source)
        [k if (isinstance)(k, EvKey) else key(k) for k in keys_]  #817 (line in Coconut source)
        ).log  #818 (line in Coconut source)
    assert press(KDown(), KEnter()) == ("save",)  #819 (line in Coconut source)
    assert press(KDown(), KDown(), KEnter()) == ("quit",)  #820 (line in Coconut source)
    assert press(KDown(), KDown(), KDown(), KEnter()) == ("other",)  #821 (line in Coconut source)
    # a key works without choosing its entry
    assert press(key("s", MCtrl())) == ("save",)  #823 (line in Coconut source)



def test_suspending():  #826 (line in Coconut source)
    first = unIO(with_events((10, 3), [key("s"),]))  #827 (line in Coconut source)
    second = unIO(with_events((10, 3), [key("+"), key(KEsc())]))  #828 (line in Coconut source)

    @_coconut_tco  #830 (line in Coconut source)
    def handle(event: Event) -> EventM[T.Any, int, Unit]:  #830 (line in Coconut source)
        if event == key("s"):  #831 (line in Coconut source)
            return _coconut_tail_call_of(suspendAndResume)(IO(lambda: 10))  #831 (line in Coconut source)
        return _coconut_tail_call_of(counting)(event)  #831 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"Event": lambda: Event, "EventM": lambda: EventM, "T": lambda: T, "int": lambda: int, "Unit": lambda: Unit})  #830 (line in Coconut source)


    final, last = unIO(  #833 (line in Coconut source)
        customMainWithVty(  #834 (line in Coconut source)
            first, pure(second), nothing, app_of(lambda n: str_(str(n)), of_keys(handle)), 0))  #835 (line in Coconut source)
    assert (final, last is second) == (11, True)  #838 (line in Coconut source)


# Files:



def test_file_browser(tmp_path: T.Any):  #844 (line in Coconut source)
    (tmp_path / "docs").mkdir()  #845 (line in Coconut source)
    (tmp_path / "docs" / "inside.txt").write_text("x")  #846 (line in Coconut source)
    (tmp_path / "a.txt").write_text("a" * 1536)  #847 (line in Coconut source)
    (tmp_path / "b.py").write_text("b")  #848 (line in Coconut source)
    browser = unIO(newFileBrowser(selectNonDirectories, "files", Just(str(tmp_path))))  #849 (line in Coconut source)
    names = lambda b: [info.fileInfoFilename for info in b.fileBrowserEntries.listElements]  #850 (line in Coconut source)
    assert names(browser) == ["..", "docs", "a.txt", "b.py"]  #851 (line in Coconut source)
    assert (  #852 (line in Coconut source)
        names(setFileBrowserEntryFilter(Just(_coconut_partial(fileExtensionMatch, "txt")), browser))  #853 (line in Coconut source)
        == ["..", "docs", "a.txt"])  #854 (line in Coconut source)
    press = _coconut_partial(_keys_on, _coconut_partial(renderFileBrowser, True), handleFileBrowserEvent, browser)  #856 (line in Coconut source)
    selected = lambda b: [info.fileInfoFilename for info in fileBrowserSelection(b)]  #857 (line in Coconut source)
    assert selected(press(KDown(), KDown(), KEnter())) == ["a.txt",]  #858 (line in Coconut source)
    assert selected(press(KDown(), KDown(), " ", KDown(), " ")) == ["a.txt", "b.py"]  #859 (line in Coconut source)
    assert names(press(KDown(), KEnter())) == ["..", "inside.txt"]  #860 (line in Coconut source)
    assert names(press("/", "t", "x")) == ["a.txt",]  #861 (line in Coconut source)
    assert fileBrowserIsSearching(press("/", "t")) and not fileBrowserIsSearching(  #862 (line in Coconut source)
        press("/", "t", key("c", MCtrl())))  #863 (line in Coconut source)
    at_file = press(KDown(), KDown())  #865 (line in Coconut source)
    assert "a.txt: file, 1.5K" in drawn(60, 8, renderFileBrowser(True, at_file))  #866 (line in Coconut source)
    assert fileBrowserCursor(at_file).__fmap__(((lambda _coconut_obj: _coconut_obj.fileInfoFilename) if TYPE_CHECKING else _coconut.operator.attrgetter("fileInfoFilename"))) == Just("a.txt")  #867 (line in Coconut source)
    assert [prettyFileSize(n) for n in (0, 1536, 3 * 2**30)] == [  #868 (line in Coconut source)
        "0 bytes", "1.5K", "3.0G"]  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_browser)  #844 (line in Coconut source)


def test_file_browser_errors(tmp_path: T.Any):  #873 (line in Coconut source)
    browser = unIO(newFileBrowser(const(True), "files", Just(str(tmp_path / "missing"))))  #874 (line in Coconut source)
    assert (isinstance)(browser.fileBrowserException, Just)  #875 (line in Coconut source)


# Themes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_browser_errors)  #873 (line in Coconut source)


def test_themes(tmp_path: T.Any):  #881 (line in Coconut source)
    theme = newTheme(  #882 (line in Coconut source)
        (on)(white, blue),  #883 (line in Coconut source)
        [(attrName("error"), fg(red)), (attrName("a") + attrName("b"), defAttr)])  #884 (line in Coconut source)
    path = str(tmp_path / "theme.ini")  #886 (line in Coconut source)
    (tmp_path / "theme.ini").write_text(  #887 (line in Coconut source)
        "[default]\ndefault.bg = black\n\n[other]\nerror.fg = brightGreen\na.b.style = [bold, underline]\n")  #888 (line in Coconut source)
    changed = (either)(error, ident, unIO(loadCustomizations(path, theme)))  #890 (line in Coconut source)
    attrs = themeToAttrMap(changed)  #891 (line in Coconut source)
    assert attrMapLookup(attrName("zzz"), attrs) == (on)(white, black)  #892 (line in Coconut source)
    assert "brightGreen" not in str(attrMapLookup(attrName("error"), attrs))  #893 (line in Coconut source)
    # what was read is what's written
    unIO(saveCustomizations(path, changed))  #895 (line in Coconut source)
    assert unIO(loadCustomizations(path, theme)) == Right(changed)  #896 (line in Coconut source)
    unIO(saveTheme(path, theme))  #897 (line in Coconut source)
    assert unIO(loadCustomizations(path, theme)).__fmap__(themeToAttrMap) == Right(  #898 (line in Coconut source)
        themeToAttrMap(theme))  #899 (line in Coconut source)
    (tmp_path / "theme.ini").write_text("[other]\nerror.fg = nonsense\n")  #901 (line in Coconut source)
    assert (isinstance)(unIO(loadCustomizations(path, theme)), Left)  #902 (line in Coconut source)


# Animations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_themes)  #881 (line in Coconut source)


def test_clips():  #908 (line in Coconut source)
    clip = newClip_([str_("a"), str_("b"), str_("c")])  #909 (line in Coconut source)
    frame = lambda n, c: drawn(  #910 (line in Coconut source)
        1, 1, renderAnimation(const(str_("-")), (), Just(Animation(n, 1, c)))  #911 (line in Coconut source)
        )[0]  #912 (line in Coconut source)
    frames = lambda c: "".join([frame(_coconut_comp_n, c) for _coconut_comp_n in range(clipLength(c))])  #913 (line in Coconut source)
    assert (frames(clip), frames(reverseClip(clip)), frames(pingPongClip(clip))) == (  #914 (line in Coconut source)
        "abc", "cba", "abcb")  #915 (line in Coconut source)
    assert drawn(1, 1, renderAnimation(const(str_("-")), (), nothing)) == ["-",]  #917 (line in Coconut source)



def test_animations():  #920 (line in Coconut source)
    events: BChan[T.Any] = unIO(newBChan(100))  #921 (line in Coconut source)
    manager = unIO(startAnimationManager(25, events, ident))  #922 (line in Coconut source)
    clip = newClip_([str_("a"), str_("b"), str_("c")])  #923 (line in Coconut source)

    class State(_coconut.NamedTuple("State", [("clip", 'T.Any'), ("seen", 'T.Tuple[T.Any, ...]')])):  #925 (line in Coconut source)
        __slots__ = ()  #925 (line in Coconut source)
        _coconut_is_data = True  #925 (line in Coconut source)
        __match_args__ = ('clip', 'seen')  #925 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #925 (line in Coconut source)
        def __eq__(self, other):  #925 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #925 (line in Coconut source)
        def __hash__(self):  #925 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #925 (line in Coconut source)
        if not TYPE_CHECKING:  #925 (line in Coconut source)
            clip: T.Any  #925 (line in Coconut source)
            seen: T.Tuple[T.Any, ...]  #925 (line in Coconut source)
            _coconut_data_hide_base_types = _coconut.data_hide_base_types()  #925 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #925 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #925 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #925 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #925 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #925 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (clip, seen,) = _coconut.data_field_getters(2)  #925 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #925 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T}, data_fields=('clip', 'seen'))  #925 (line in Coconut source)

    @do  #927 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "EventM": lambda: not TYPE_CHECKING and EventM, "State": lambda: not TYPE_CHECKING and State})  #928 (line in Coconut source)
    async def handle(event: T.Any) -> EventM[T.Any, State, T.Any]:  #928 (line in Coconut source)
        _coconut_case_match_to_2 = event  #929 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #930 (line in Coconut source)
        if TYPE_CHECKING:  #930 (line in Coconut source)
            _coconut_match_set_name_change = _coconut.unmatched  #930 (line in Coconut source)
            change = _coconut.unmatched  #930 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, AppEvent if TYPE_CHECKING or _coconut_type(AppEvent) is _coconut_type else _coconut_checkable(AppEvent)):  #930 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_2, AppEvent, 'AppEvent', 1)  # type: _coconut_matched_fields  #930 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #930 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_temp_10[0]  #930 (line in Coconut source)
                _coconut_case_match_check_2 = True  #930 (line in Coconut source)
        if _coconut_case_match_check_2:  #930 (line in Coconut source)
            change = _coconut_match_set_name_change  #930 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #930 (line in Coconut source)
            await change  #931 (line in Coconut source)
            state: State = await get  #932 (line in Coconut source)
            index = state.clip.__fmap__(((lambda _coconut_obj: _coconut_obj.animationFrameIndex) if TYPE_CHECKING else _coconut.operator.attrgetter("animationFrameIndex")))  #933 (line in Coconut source)
            await modify(_coconut.operator.methodcaller("_replace", seen=state.seen + (index,)))  #934 (line in Coconut source)
            return halt if index == nothing else pure(())  #935 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #936 (line in Coconut source)
            return pure(())  #937 (line in Coconut source)


    app: App[T.Any, T.Any, T.Any] = App(  #939 (line in Coconut source)
        const([]),  #940 (line in Coconut source)
        handle,  #941 (line in Coconut source)
        appStartEvent=startAnimation(manager, clip, 30, Once(), field("clip")))  #942 (line in Coconut source)
    vty = unIO(with_events((5, 2), []))  #944 (line in Coconut source)
    final, _ = unIO(  #945 (line in Coconut source)
        customMainWithVty(vty, pure(vty), Just(events), app, State(nothing, ())))  #946 (line in Coconut source)
    unIO(stopAnimationManager(manager))  #948 (line in Coconut source)
    seen = [x.x for x in final.seen if (isinstance)(x, Just)]  #949 (line in Coconut source)
    assert seen[0] == 0 and seen == sorted(seen) and final.seen[-1] == nothing  #950 (line in Coconut source)
