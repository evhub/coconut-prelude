#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaf8537f7

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Brick/Widgets/MenuBar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Widgets.MenuBar: a row of menus, one of which can be open.

    bar = newMenuBar([fileMenu, editMenu])

Draw it with renderMenuBar, and pass events to handleMenuBarEvent; the left
and right arrow keys go from menu to menu.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Brick.Types.EventM import EventM  #15 (line in Coconut source)
from prelude.Brick.Types.Internal import BrickEvent  #16 (line in Coconut source)
from prelude.Brick.Types.Internal import MouseDown  #16 (line in Coconut source)
from prelude.Brick.Types.Internal import VtyEvent  #16 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #16 (line in Coconut source)
from prelude.Brick.Widgets.Core import Max  #17 (line in Coconut source)
from prelude.Brick.Widgets.Core import Pad  #17 (line in Coconut source)
from prelude.Brick.Widgets.Core import hBox  #17 (line in Coconut source)
from prelude.Brick.Widgets.Core import padLeft  #17 (line in Coconut source)
from prelude.Brick.Widgets.Core import padRight  #17 (line in Coconut source)
from prelude.Brick.Widgets.Core import withDefAttr  #17 (line in Coconut source)
from prelude.Brick.Widgets.Menu import LeftToRight  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import Menu  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import MenuOrientation  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import MenuRegion  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import MenuTitle  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import closeMenu  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import handleMenuEvent  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import menuTitleAttr  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import openMenu  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import renderMenu  #18 (line in Coconut source)
from prelude.Brick.Widgets.Menu import setMenuOrientation  #18 (line in Coconut source)
from prelude.Control.Lens.At import ix  #28 (line in Coconut source)
from prelude.Control.Lens.Getter import use  #29 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #30 (line in Coconut source)
from prelude.Control.Lens.Setter import modifying  #31 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #32 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KLeft  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KRight  #33 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_MenuBar(_coconut.typing.Tuple['MenuOrientation', 'T.Tuple[Menu[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0]):  #36 (line in Coconut source)
        __match_args__ = ('menuBarOrientation', 'menuBarMenus')  #36 (line in Coconut source)
        def __new__(cls,  #36 (line in Coconut source)
            menuBarOrientation: 'MenuOrientation',  #37 (line in Coconut source)
            menuBarMenus: 'T.Tuple[Menu[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0], ...]'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def menuBarOrientation(self) -> 'MenuOrientation':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def menuBarMenus(self) -> 'T.Tuple[Menu[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0], ...]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_MenuBar(_coconut.NamedTuple("MenuBar", [("menuBarOrientation", 'MenuOrientation'), ("menuBarMenus", 'T.Tuple[Menu[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0], ...]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class MenuBar(_coconut_data_fields_MenuBar[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0]):  #36 (line in Coconut source)
    """data MenuBar s n k"""  #40 (line in Coconut source)


    #: type SimpleMenuBar s n = MenuBar s n (EventM n s ())
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('menuBarOrientation', 'menuBarMenus')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        menuBarOrientation: MenuOrientation  #36 (line in Coconut source)
        menuBarMenus: T.Tuple[Menu[_coconut_typevar_S_0, _coconut_typevar_N_0, _coconut_typevar_K_0], ...]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (menuBarOrientation, menuBarMenus,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('menuBarOrientation', 'menuBarMenus'))  #36 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    SimpleMenuBar = _coconut.TypeAliasType("SimpleMenuBar", 'MenuBar[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    SimpleMenuBar = _coconut_type_alias('SimpleMenuBar', 'MenuBar[T.Any, T.Any, T.Any]', _coconut.globals())  #44 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    DispatchingMenuBar = _coconut.TypeAliasType("DispatchingMenuBar", 'MenuBar[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    DispatchingMenuBar = _coconut_type_alias('DispatchingMenuBar', 'MenuBar[T.Any, T.Any, T.Any]', _coconut.globals())  #45 (line in Coconut source)



_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #48 (line in Coconut source)

def newMenuBar(menus: _coconut.typing.Iterable[Menu[_coconut_typevar_S_1, _coconut_typevar_N_1, _coconut_typevar_K_1]]) -> MenuBar[_coconut_typevar_S_1, _coconut_typevar_N_1, _coconut_typevar_K_1]:  #48 (line in Coconut source)
    """newMenuBar :: Ord n => [Menu s n k] -> MenuBar s n k -- at least one, with different names"""  #49 (line in Coconut source)
    entries = tuple(menus)  #50 (line in Coconut source)
    if not entries:  #51 (line in Coconut source)
        raise ValueError("newMenuBar requires a non-empty list")  #52 (line in Coconut source)
    if len({m.menuTitleName for m in entries}) < len(entries):  #53 (line in Coconut source)
        raise ValueError(  #54 (line in Coconut source)
            "newMenuBar: all menus must use unique resource name constructors")  #55 (line in Coconut source)
    return MenuBar(LeftToRight(), entries)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMenuBar)  #48 (line in Coconut source)


def _open_index(bar: MenuBar[T.Any, T.Any, T.Any]) -> Maybe[int]:  #60 (line in Coconut source)
    return next((Just(i) for i, m in enumerate(bar.menuBarMenus) if m.menuIsOpen), nothing)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_index)  #60 (line in Coconut source)


def hasOpenMenu(bar: MenuBar[T.Any, T.Any, T.Any]) -> bool:  #64 (line in Coconut source)
    """hasOpenMenu :: MenuBar s n k -> Bool"""  #65 (line in Coconut source)
    return any((m.menuIsOpen for m in bar.menuBarMenus))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasOpenMenu)  #64 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def closeAllMenus(bar: MenuBar[_coconut_typevar_S_2, _coconut_typevar_N_2, _coconut_typevar_K_2]) -> MenuBar[_coconut_typevar_S_2, _coconut_typevar_N_2, _coconut_typevar_K_2]:  #69 (line in Coconut source)
    """closeAllMenus :: MenuBar s n k -> MenuBar s n k"""  #70 (line in Coconut source)
    return _coconut_tail_call_of(bar._replace)(menuBarMenus=tuple(map(closeMenu, bar.menuBarMenus)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeAllMenus)  #69 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def openMenuAtIndex(index: int, bar: MenuBar[_coconut_typevar_S_3, _coconut_typevar_N_3, _coconut_typevar_K_3]) -> MenuBar[_coconut_typevar_S_3, _coconut_typevar_N_3, _coconut_typevar_K_3]:  #74 (line in Coconut source)
    """openMenuAtIndex :: Int -> MenuBar s n k -> MenuBar s n k -- and closes the others"""  #75 (line in Coconut source)
    return _coconut_tail_call_of(bar._replace)(menuBarMenus=tuple(  #76 (line in Coconut source)
        (openMenu(m) if i == index else m  #77 (line in Coconut source)
        for i, m in enumerate(closeAllMenus(bar).menuBarMenus))))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openMenuAtIndex)  #74 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def toggleMenuAtIndex(index: int, bar: MenuBar[_coconut_typevar_S_4, _coconut_typevar_N_4, _coconut_typevar_K_4]) -> MenuBar[_coconut_typevar_S_4, _coconut_typevar_N_4, _coconut_typevar_K_4]:  #82 (line in Coconut source)
    """toggleMenuAtIndex :: Int -> MenuBar s n k -> MenuBar s n k"""  #83 (line in Coconut source)
    if _open_index(bar) == Just(index):  #86 (line in Coconut source)
        return _coconut_tail_call_of(closeAllMenus)(bar)  #85 (line in Coconut source)
    return _coconut_tail_call_of(openMenuAtIndex)(index, bar)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toggleMenuAtIndex)  #82 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #91 (line in Coconut source)

def _with_name(  #91 (line in Coconut source)
    func: _coconut.typing.Callable[[int, MenuBar[_coconut_typevar_S_5, _coconut_typevar_N_5, _coconut_typevar_K_5]], MenuBar[_coconut_typevar_S_5, _coconut_typevar_N_5, _coconut_typevar_K_5]],  #92 (line in Coconut source)
    make_name: _coconut.typing.Callable[[MenuRegion], _coconut_typevar_N_5],  #93 (line in Coconut source)
    bar: MenuBar[_coconut_typevar_S_5, _coconut_typevar_N_5, _coconut_typevar_K_5]  #94 (line in Coconut source)
    ) -> MenuBar[_coconut_typevar_S_5, _coconut_typevar_N_5, _coconut_typevar_K_5]:  #95 (line in Coconut source)
    return next((  #96 (line in Coconut source)
            func(i, bar)  #98 (line in Coconut source)
            for i, m in enumerate(bar.menuBarMenus)  #99 (line in Coconut source)
            if m.menuTitleName == make_name(MenuTitle())),  #100 (line in Coconut source)
        bar)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_name)  #91 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def openNamedMenu(  #106 (line in Coconut source)
    make_name: _coconut.typing.Callable[[MenuRegion], _coconut_typevar_N_6],  #107 (line in Coconut source)
    bar: MenuBar[_coconut_typevar_S_6, _coconut_typevar_N_6, _coconut_typevar_K_6]  #108 (line in Coconut source)
    ) -> MenuBar[_coconut_typevar_S_6, _coconut_typevar_N_6, _coconut_typevar_K_6]:  #109 (line in Coconut source)
    """openNamedMenu :: Eq n => (MenuRegion -> n) -> MenuBar s n k -> MenuBar s n k -- the one made with this"""  #110 (line in Coconut source)
    return _coconut_tail_call_of(_with_name)(openMenuAtIndex, make_name, bar)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openNamedMenu)  #106 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def toggleNamedMenu(  #114 (line in Coconut source)
    make_name: _coconut.typing.Callable[[MenuRegion], _coconut_typevar_N_7],  #115 (line in Coconut source)
    bar: MenuBar[_coconut_typevar_S_7, _coconut_typevar_N_7, _coconut_typevar_K_7]  #116 (line in Coconut source)
    ) -> MenuBar[_coconut_typevar_S_7, _coconut_typevar_N_7, _coconut_typevar_K_7]:  #117 (line in Coconut source)
    """toggleNamedMenu :: Eq n => (MenuRegion -> n) -> MenuBar s n k -> MenuBar s n k"""  #118 (line in Coconut source)
    return _coconut_tail_call_of(_with_name)(toggleMenuAtIndex, make_name, bar)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toggleNamedMenu)  #114 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #122 (line in Coconut source)

def setMenuBarOrientation(  #122 (line in Coconut source)
    orientation: MenuOrientation,  #123 (line in Coconut source)
    bar: MenuBar[_coconut_typevar_S_8, _coconut_typevar_N_8, _coconut_typevar_K_8]  #124 (line in Coconut source)
    ) -> MenuBar[_coconut_typevar_S_8, _coconut_typevar_N_8, _coconut_typevar_K_8]:  #125 (line in Coconut source)
    """setMenuBarOrientation :: MenuOrientation -> MenuBar s n k -> MenuBar s n k"""  #126 (line in Coconut source)
    return MenuBar(orientation, tuple(_coconut.map(_coconut_partial(setMenuOrientation, orientation), bar.menuBarMenus)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMenuBarOrientation)  #122 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def renderMenuBar(state: _coconut_typevar_S_9, bar: MenuBar[_coconut_typevar_S_9, _coconut_typevar_N_9, T.Any]) -> Widget[_coconut_typevar_N_9]:  #130 (line in Coconut source)
    """renderMenuBar :: Ord n => s -> MenuBar s n k -> Widget n -- all the way across"""  #131 (line in Coconut source)
    _coconut_where_titles_0 = hBox([padLeft(Pad(1), renderMenu(state, m)) for m in bar.menuBarMenus])  #135 (line in Coconut source)


    return _coconut_tail_call_of(withDefAttr)(menuTitleAttr, padRight(Max(), _coconut_where_titles_0) if bar.menuBarOrientation == LeftToRight() else padLeft(  #132 (line in Coconut source)
        Max(), padRight(Pad(1), _coconut_where_titles_0)))  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderMenuBar)  #130 (line in Coconut source)


@do  #138 (line in Coconut source)
@_coconut_lazy_annotated  #139 (line in Coconut source)
async def handleMenuBarEvent(  #139 (line in Coconut source)
    which: Lens,  #140 (line in Coconut source)
    event: BrickEvent[T.Any, T.Any]  #141 (line in Coconut source)
    ) -> EventM[T.Any, T.Any, bool]:  #142 (line in Coconut source)
    """
    handleMenuBarEvent :: Eq n => Lens' s (MenuBar s n k) -> BrickEvent n e -> EventM n s Bool
    -- gives if there was anything to do
    """  #146 (line in Coconut source)
    bar: MenuBar[T.Any, T.Any, T.Any] = await use(which)  #147 (line in Coconut source)
    _coconut_case_match_to_0 = event  #148 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #149 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #149 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.unmatched  #149 (line in Coconut source)
        key = _coconut.unmatched  #149 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, VtyEvent if TYPE_CHECKING or _coconut_type(VtyEvent) is _coconut_type else _coconut_checkable(VtyEvent)):  #149 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, VtyEvent, 'VtyEvent', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #149 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #149 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_2, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey)):  #149 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #149 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_3[0]  #149 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_temp_3[0]  #149 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3[1]  #149 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 0):  #149 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #149 (line in Coconut source)
    if _coconut_case_match_check_0:  #149 (line in Coconut source)
        _coconut_case_match_check_0 = False  #149 (line in Coconut source)
        if not _coconut_case_match_check_0:  #149 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_0, KLeft if TYPE_CHECKING or _coconut_type(KLeft) is _coconut_type else _coconut_checkable(KLeft)):  #149 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_0, KLeft, 'KLeft', 0)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #149 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #149 (line in Coconut source)

        if not _coconut_case_match_check_0:  #149 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_0  #149 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_6, KRight if TYPE_CHECKING or _coconut_type(KRight) is _coconut_type else _coconut_checkable(KRight)):  #149 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, KRight, 'KRight', 0)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #149 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #149 (line in Coconut source)

    if _coconut_case_match_check_0:  #149 (line in Coconut source)
        key = _coconut_match_set_name_key  #149 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #149 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case VtyEvent(EvKey((KLeft() or KRight()) as key, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            assert _coconut.isinstance(event, VtyEvent)  #149 (line in Coconut source)
            assert _coconut.isinstance(key, (KLeft, KRight))  #149 (line in Coconut source)
        handled = await _in_open_menu(which, bar, event)  #150 (line in Coconut source)
        if not handled:  #151 (line in Coconut source)
            await modifying(which, _coconut_partial(_step, -1 if key == KLeft() else 1))  #152 (line in Coconut source)
        return pure(True)  #153 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #154 (line in Coconut source)
            name = _coconut.unmatched  #154 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, MouseDown if TYPE_CHECKING or _coconut_type(MouseDown) is _coconut_type else _coconut_checkable(MouseDown)):  #154 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, MouseDown, 'MouseDown', 4)  # type: _coconut_matched_fields  #154 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #154 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_8[0]  #154 (line in Coconut source)
                _coconut_case_match_check_0 = True  #154 (line in Coconut source)
        if _coconut_case_match_check_0:  #154 (line in Coconut source)
            name = _coconut_match_set_name_name  #154 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                assert _coconut.isinstance(event, MouseDown)  #154 (line in Coconut source)
            clicked = [  #155 (line in Coconut source)
                i for i, m in enumerate(bar.menuBarMenus) if m.menuTitleName == name]  #156 (line in Coconut source)
            if not clicked:  #158 (line in Coconut source)
                return _in_open_menu(which, bar, event)  #159 (line in Coconut source)
            if not bar.menuBarMenus[clicked[0]].menuIsOpen:  #160 (line in Coconut source)
                await modifying(which, _coconut_partial(openMenuAtIndex, clicked[0]))  #161 (line in Coconut source)
            return pure(True)  #162 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(MouseDown, 4)[0] or MouseDown)  #163 (line in Coconut source)
        return _in_open_menu(which, bar, event)  #164 (line in Coconut source)



@_coconut_tco  #167 (line in Coconut source)
def _in_open_menu(  #167 (line in Coconut source)
    which: Lens,  #168 (line in Coconut source)
    bar: MenuBar[T.Any, T.Any, T.Any],  #169 (line in Coconut source)
    event: BrickEvent[T.Any, T.Any]  #170 (line in Coconut source)
    ) -> EventM[T.Any, T.Any, bool]:  #171 (line in Coconut source)
    _coconut_case_match_to_1 = _open_index(bar)  #172 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #173 (line in Coconut source)
        _coconut_match_set_name_i = _coconut.unmatched  #173 (line in Coconut source)
        i = _coconut.unmatched  #173 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #173 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #173 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_9[0]  #173 (line in Coconut source)
            _coconut_case_match_check_1 = True  #173 (line in Coconut source)
    if _coconut_case_match_check_1:  #173 (line in Coconut source)
        i = _coconut_match_set_name_i  #173 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #173 (line in Coconut source)
        return _coconut_tail_call_of(handleMenuEvent)(_coconut_forward_compose(ix(i), field("menuBarMenus"), which), event)  #173 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #174 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #174 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #174 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #174 (line in Coconut source)
                _coconut_case_match_check_1 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #174 (line in Coconut source)
            return _coconut_tail_call_of(pure)(False)  #174 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #172 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #172 (line in Coconut source)
                _coconut.match_already_handled()  #172 (line in Coconut source)
            else:  #172 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #172 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #172 (line in Coconut source)

    raise _coconut_MatchError('match _open_index(bar):', _coconut_case_match_to_1)  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_open_menu)  #167 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _step(by: int, bar: MenuBar[T.Any, T.Any, T.Any]) -> MenuBar[T.Any, T.Any, T.Any]:  #177 (line in Coconut source)
    _coconut_case_match_to_2 = _open_index(bar)  #178 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #179 (line in Coconut source)
    if TYPE_CHECKING:  #179 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #179 (line in Coconut source)
        _coconut_match_set_name_i = _coconut.unmatched  #179 (line in Coconut source)
        i = _coconut.unmatched  #179 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #179 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #179 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_11[0]  #179 (line in Coconut source)
            _coconut_case_match_check_2 = True  #179 (line in Coconut source)
    if _coconut_case_match_check_2:  #179 (line in Coconut source)
        i = _coconut_match_set_name_i  #179 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #179 (line in Coconut source)
        return _coconut_tail_call_of(openMenuAtIndex)((i + by) % len(bar.menuBarMenus), bar)  #179 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #180 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #180 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #180 (line in Coconut source)
                _coconut_case_match_check_2 = True  #180 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #180 (line in Coconut source)
            return bar  #180 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #178 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #178 (line in Coconut source)
                _coconut.match_already_handled()  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #178 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #178 (line in Coconut source)

    raise _coconut_MatchError('match _open_index(bar):', _coconut_case_match_to_2)  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #177 (line in Coconut source)


__all__ = [  #183 (line in Coconut source)
    "MenuBar",  #184 (line in Coconut source)
    "newMenuBar",  #185 (line in Coconut source)
    "hasOpenMenu",  #186 (line in Coconut source)
    "closeAllMenus",  #187 (line in Coconut source)
    "openMenuAtIndex",  #188 (line in Coconut source)
    "toggleMenuAtIndex",  #189 (line in Coconut source)
    "openNamedMenu",  #190 (line in Coconut source)
    "toggleNamedMenu",  #191 (line in Coconut source)
    "setMenuBarOrientation",  #192 (line in Coconut source)
    "renderMenuBar",  #193 (line in Coconut source)
    "handleMenuBarEvent",  #194 (line in Coconut source)
    "SimpleMenuBar",  #195 (line in Coconut source)
    "DispatchingMenuBar"]  #196 (line in Coconut source)
