#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb5609596

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Brick/Widgets/List.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Widgets.List: lists with one element selected, that scroll to show it.

    entries = list_("entries", ["one", "two", "three"], 1)
    renderList((selected, entry) => str_(entry), True, entries)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Brick.AttrMap import attrName  #14 (line in Coconut source)
from prelude.Brick.Main import lookupViewport  #15 (line in Coconut source)
from prelude.Brick.Types.EventM import EventM  #16 (line in Coconut source)
from prelude.Brick.Types.EventM import get  #16 (line in Coconut source)
from prelude.Brick.Types.EventM import modify  #16 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Greedy  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Vertical  #17 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #17 (line in Coconut source)
from prelude.Brick.Util import clamp  #26 (line in Coconut source)
from prelude.Brick.Widgets.Core import Pad  #27 (line in Coconut source)
from prelude.Brick.Widgets.Core import padTop  #27 (line in Coconut source)
from prelude.Brick.Widgets.Core import vBox  #27 (line in Coconut source)
from prelude.Brick.Widgets.Core import viewport  #27 (line in Coconut source)
from prelude.Brick.Widgets.Core import visible  #27 (line in Coconut source)
from prelude.Brick.Widgets.Core import withDefAttr  #27 (line in Coconut source)
from prelude.Control.Lens.At import ix  #28 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #29 (line in Coconut source)
from prelude.Control.Lens.Traversal import traversal  #30 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #31 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #32 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Event  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDown  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnd  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KHome  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageDown  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageUp  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUp  #33 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MCtrl  #33 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_List(_coconut.typing.Tuple['T.Tuple[_coconut_typevar_E_0, ...]', 'Maybe[int]', '_coconut_typevar_N_0', 'int', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_E_0]):  #38 (line in Coconut source)
        __match_args__ = ('listElements', 'listSelected', 'listName', 'listItemHeight', 'listScrollWrap')  #38 (line in Coconut source)
        def __new__(cls,  #38 (line in Coconut source)
            listElements: 'T.Tuple[_coconut_typevar_E_0, ...]',  #39 (line in Coconut source)
            listSelected: 'Maybe[int]',  #40 (line in Coconut source)
            listName: '_coconut_typevar_N_0',  #41 (line in Coconut source)
            listItemHeight: 'int',  #42 (line in Coconut source)
            listScrollWrap: 'bool'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def listElements(self) -> 'T.Tuple[_coconut_typevar_E_0, ...]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def listSelected(self) -> 'Maybe[int]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def listName(self) -> '_coconut_typevar_N_0':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def listItemHeight(self) -> 'int':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def listScrollWrap(self) -> 'bool':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_List(_coconut.NamedTuple("List", [("listElements", 'T.Tuple[_coconut_typevar_E_0, ...]'), ("listSelected", 'Maybe[int]'), ("listName", '_coconut_typevar_N_0'), ("listItemHeight", 'int'), ("listScrollWrap", 'bool')]), _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_E_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class List(_coconut_data_fields_List[_coconut_typevar_N_0, _coconut_typevar_E_0], _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_E_0]):  #38 (line in Coconut source)
    """
    data GenericList n t e = List {listElements :: t e, listSelected :: Maybe Int, listName :: n,
        listItemHeight :: Int, listScrollWrap :: Bool} -- instance Functor, Foldable, Traversable
    -- its elements are always a tuple here
    """  #49 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('listElements', 'listSelected', 'listName', 'listItemHeight', 'listScrollWrap')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        listElements: T.Tuple[_coconut_typevar_E_0, ...]  #38 (line in Coconut source)
        listSelected: Maybe[int]  #38 (line in Coconut source)
        listName: _coconut_typevar_N_0  #38 (line in Coconut source)
        listItemHeight: int  #38 (line in Coconut source)
        listScrollWrap: bool  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listElements, listSelected, listName, listItemHeight, listScrollWrap,) = _coconut.data_field_getters(5)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    def __new__(cls,  #38 (line in Coconut source)
        listElements: T.Tuple[_coconut_typevar_E_0, ...],  #39 (line in Coconut source)
        listSelected: Maybe[int],  #40 (line in Coconut source)
        listName: _coconut_typevar_N_0,  #41 (line in Coconut source)
        listItemHeight: int,  #42 (line in Coconut source)
        listScrollWrap: bool=False):  #43 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (listElements, listSelected, listName, listItemHeight, listScrollWrap))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #38 (line in Coconut source)
        _field_defaults = {"listScrollWrap": __new__.__defaults__[0]}  #38 (line in Coconut source)

    def __getName__(self) -> _coconut_typevar_N_0:  #51 (line in Coconut source)
        return self.listName  #51 (line in Coconut source)


    def __fmap__(  #53 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_B_0]) -> List[_coconut_typevar_N_0, _coconut_typevar_B_0]:  #54 (line in Coconut source)
        return List(  #53 (line in Coconut source)
            tuple(map(func, self.listElements)), *self[1:])  #54 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_E_0]:  #57 (line in Coconut source)
        return self.listElements  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda elements: List(elements, *self[1:]), traverse(func, self.listElements))  #60 (line in Coconut source)


    #: listElementsL, listSelectedL, listNameL, listItemHeightL, listScrollWrapL :: Lens'

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listElements', 'listSelected', 'listName', 'listItemHeight', 'listScrollWrap'))  #60 (line in Coconut source)

listElementsL = field("listElements")  #64 (line in Coconut source)
listSelectedL = field("listSelected")  #65 (line in Coconut source)
listNameL = field("listName")  #66 (line in Coconut source)
listItemHeightL = field("listItemHeight")  #67 (line in Coconut source)
listScrollWrapL = field("listScrollWrap")  #68 (line in Coconut source)

#: listAttr, listSelectedAttr, listSelectedFocusedAttr :: AttrName
listAttr = attrName("list")  #71 (line in Coconut source)
listSelectedAttr = listAttr + attrName("selected")  #72 (line in Coconut source)
listSelectedFocusedAttr = listSelectedAttr + attrName("focused")  #73 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #76 (line in Coconut source)

def list_(name: _coconut_typevar_N_1, elements: _coconut.typing.Iterable[_coconut_typevar_E_1], item_height: int) -> List[_coconut_typevar_N_1, _coconut_typevar_E_1]:  #76 (line in Coconut source)
    """list :: Foldable t => n -> t e -> Int -> GenericList n t e -- the first is selected"""  #77 (line in Coconut source)
    _coconut_where_everything_0 = tuple(elements)  #81 (line in Coconut source)


    # Events:


    return List(  #78 (line in Coconut source)
        _coconut_where_everything_0, Just(0) if _coconut_where_everything_0 else nothing, name, max(1, item_height))  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #76 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _modified(  #87 (line in Coconut source)
    func: _coconut.typing.Callable[[List[T.Any, T.Any]], List[T.Any, T.Any]]  #88 (line in Coconut source)
    ) -> EventM[T.Any, List[T.Any, T.Any], Unit]:  #89 (line in Coconut source)
    return _coconut_tail_call_of(modify)(func)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modified)  #87 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def handleListEvent(event: Event) -> EventM[T.Any, List[T.Any, T.Any], Unit]:  #92 (line in Coconut source)
    """
    handleListEvent :: (Foldable t, Splittable t, Ord n) => Event -> EventM n (GenericList n t e) ()
    -- the arrow keys, page up and down, home, and end
    """  #96 (line in Coconut source)
    _coconut_case_match_to_0 = event  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #98 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))  #98 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #98 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #98 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #98 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #98 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #98 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_0[1]  #98 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_1, KUp if TYPE_CHECKING or _coconut_type(KUp) is _coconut_type else _coconut_checkable(KUp))) and ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #98 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, KUp, 'KUp', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #98 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #98 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #98 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KUp(), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return _coconut_tail_call_of(_modified)(listMoveUp)  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #99 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #99 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #99 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #99 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4[1]  #99 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, KDown if TYPE_CHECKING or _coconut_type(KDown) is _coconut_type else _coconut_checkable(KDown))) and ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #99 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, KDown, 'KDown', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #99 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #99 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KDown(), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
            return _coconut_tail_call_of(_modified)(listMoveDown)  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #100 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #100 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #100 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8[0]  #100 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8[1]  #100 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_9, KHome if TYPE_CHECKING or _coconut_type(KHome) is _coconut_type else _coconut_checkable(KHome))) and ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #100 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, KHome, 'KHome', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #100 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #100 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KHome(), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            return _coconut_tail_call_of(_modified)(listMoveToBeginning)  #100 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #101 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #101 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #101 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #101 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12[0]  #101 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12[1]  #101 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_13, KEnd if TYPE_CHECKING or _coconut_type(KEnd) is _coconut_type else _coconut_checkable(KEnd))) and ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 0):  #101 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, KEnd, 'KEnd', 0)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #101 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #101 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KEnd(), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #101 (line in Coconut source)
            return _coconut_tail_call_of(_modified)(listMoveToEnd)  #101 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #102 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #102 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #102 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16[0]  #102 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16[1]  #102 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_17, KPageDown if TYPE_CHECKING or _coconut_type(KPageDown) is _coconut_type else _coconut_checkable(KPageDown))) and ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 0):  #102 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, KPageDown, 'KPageDown', 0)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #102 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #102 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KPageDown(), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
            return listMovePageDown  #102 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #103 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #103 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_0, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #103 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #103 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20[0]  #103 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20[1]  #103 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_21, KPageUp if TYPE_CHECKING or _coconut_type(KPageUp) is _coconut_type else _coconut_checkable(KPageUp))) and ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 0):  #103 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, KPageUp, 'KPageUp', 0)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #103 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #103 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KPageUp(), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #103 (line in Coconut source)
            return listMovePageUp  #103 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleListEvent)  #92 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def handleListEventVi(  #107 (line in Coconut source)
    fallback: _coconut.typing.Callable[[Event], EventM[T.Any, List[T.Any, T.Any], Unit]],  #108 (line in Coconut source)
    event: Event  #109 (line in Coconut source)
    ) -> EventM[T.Any, List[T.Any, T.Any], Unit]:  #110 (line in Coconut source)
    """
    handleListEventVi :: (Foldable t, Splittable t, Ord n) =>
        (Event -> EventM n (GenericList n t e) ()) -> Event -> EventM n (GenericList n t e) ()
    -- vi's keys: j, k, g, G, and control with f, b, d, and u
    """  #115 (line in Coconut source)
    _coconut_case_match_to_1 = event  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_temp_25 = _coconut_match_temp_26 = _coconut_sentinel  #117 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))  #117 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #117 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #117 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2)  # type: _coconut_matched_fields  #117 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #117 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_temp_24[0]  #117 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_24[1]  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_27, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar))) and ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 0):  #117 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_27, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_25[0] == "k"):  #117 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #117 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("k"), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_modified)(listMoveUp)  #117 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #118 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #118 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #118 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #118 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29[0]  #118 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29[1]  #118 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_match_temp_30 or _coconut.isinstance(_coconut_match_temp_30, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)))) and ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 0):  #118 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, KChar, 'KChar', 1) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_match_temp_30 else _coconut_match_temp_30  # type: _coconut_matched_fields  #118 (line in Coconut source)
                        if (_coconut_match_temp_32 is not None) and (_coconut_match_temp_32[0] == "j"):  #118 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("j"), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #118 (line in Coconut source)
            return _coconut_tail_call_of(_modified)(listMoveDown)  #118 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #119 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #119 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #119 (line in Coconut source)
                if _coconut_match_temp_33 is not None:  #119 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33[0]  #119 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_33[1]  #119 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_match_temp_34 or _coconut.isinstance(_coconut_match_temp_34, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)))) and ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 0):  #119 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, KChar, 'KChar', 1) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #119 (line in Coconut source)
                        if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_36[0] == "g"):  #119 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #119 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("g"), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #119 (line in Coconut source)
            return _coconut_tail_call_of(_modified)(listMoveToBeginning)  #119 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #120 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #120 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #120 (line in Coconut source)
                if _coconut_match_temp_37 is not None:  #120 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37[0]  #120 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_37[1]  #120 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_match_temp_38 or _coconut.isinstance(_coconut_match_temp_38, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)))) and ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 0):  #120 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, KChar, 'KChar', 1) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_match_temp_38 else _coconut_match_temp_38  # type: _coconut_matched_fields  #120 (line in Coconut source)
                        if (_coconut_match_temp_40 is not None) and (_coconut_match_temp_40[0] == "G"):  #120 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #120 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("G"), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #120 (line in Coconut source)
            return _coconut_tail_call_of(_modified)(listMoveToEnd)  #120 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #121 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #121 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #121 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #121 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41[0]  #121 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_41[1]  #121 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_match_temp_42 or _coconut.isinstance(_coconut_match_temp_42, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)))) and ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 1):  #121 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, KChar, 'KChar', 1) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_match_temp_42 else _coconut_match_temp_42  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_43[0]  #121 (line in Coconut source)
                        if (_coconut_match_temp_44 is not None) and (_coconut_match_temp_44[0] == "f") and (_coconut.isinstance(_coconut_match_temp_45, MCtrl if TYPE_CHECKING or _coconut_type(MCtrl) is _coconut_type else _coconut_checkable(MCtrl))):  #121 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_45, MCtrl, 'MCtrl', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #121 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #121 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("f"), (MCtrl(),))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #121 (line in Coconut source)
            return listMovePageDown  #121 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #122 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #122 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #122 (line in Coconut source)
                if _coconut_match_temp_46 is not None:  #122 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46[0]  #122 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_46[1]  #122 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_match_temp_47 or _coconut.isinstance(_coconut_match_temp_47, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)))) and ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 1):  #122 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, KChar, 'KChar', 1) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_match_temp_47 else _coconut_match_temp_47  # type: _coconut_matched_fields  #122 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_48[0]  #122 (line in Coconut source)
                        if (_coconut_match_temp_49 is not None) and (_coconut_match_temp_49[0] == "b") and ((not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_match_temp_50 or _coconut.isinstance(_coconut_match_temp_50, MCtrl if TYPE_CHECKING or _coconut_type(MCtrl) is _coconut_type else _coconut_checkable(MCtrl)))):  #122 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, MCtrl, 'MCtrl', 0) if TYPE_CHECKING or _coconut_match_temp_26 is not _coconut_match_temp_50 else _coconut_match_temp_50  # type: _coconut_matched_fields  #122 (line in Coconut source)
                            if _coconut_match_temp_51 is not None:  #122 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #122 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("b"), (MCtrl(),))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #122 (line in Coconut source)
            return listMovePageUp  #122 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #123 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #123 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #123 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #123 (line in Coconut source)
                if _coconut_match_temp_52 is not None:  #123 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52[0]  #123 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_52[1]  #123 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_match_temp_53 or _coconut.isinstance(_coconut_match_temp_53, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)))) and ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_54, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_54) == 1):  #123 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, KChar, 'KChar', 1) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_match_temp_53 else _coconut_match_temp_53  # type: _coconut_matched_fields  #123 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_54[0]  #123 (line in Coconut source)
                        if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_55[0] == "d") and ((not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_match_temp_56 or _coconut.isinstance(_coconut_match_temp_56, MCtrl if TYPE_CHECKING or _coconut_type(MCtrl) is _coconut_type else _coconut_checkable(MCtrl)))):  #123 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, MCtrl, 'MCtrl', 0) if TYPE_CHECKING or _coconut_match_temp_26 is not _coconut_match_temp_56 else _coconut_match_temp_56  # type: _coconut_matched_fields  #123 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #123 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #123 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("d"), (MCtrl(),))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #123 (line in Coconut source)
            return _coconut_tail_call_of(listMoveByPages)(0.5)  #123 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #124 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, EvKey if TYPE_CHECKING or _coconut_type(EvKey) is _coconut_type else _coconut_checkable(EvKey))):  #124 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_fields(_coconut_case_match_to_1, EvKey, 'EvKey', 2) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #124 (line in Coconut source)
                if _coconut_match_temp_58 is not None:  #124 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_temp_58[0]  #124 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_58[1]  #124 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_match_temp_59 or _coconut.isinstance(_coconut_match_temp_59, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)))) and ((_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_60, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_60) == 1):  #124 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_59, KChar, 'KChar', 1) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_match_temp_59 else _coconut_match_temp_59  # type: _coconut_matched_fields  #124 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_60[0]  #124 (line in Coconut source)
                        if (_coconut_match_temp_61 is not None) and (_coconut_match_temp_61[0] == "u") and ((not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_match_temp_62 or _coconut.isinstance(_coconut_match_temp_62, MCtrl if TYPE_CHECKING or _coconut_type(MCtrl) is _coconut_type else _coconut_checkable(MCtrl)))):  #124 (line in Coconut source)
                            _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, MCtrl, 'MCtrl', 0) if TYPE_CHECKING or _coconut_match_temp_26 is not _coconut_match_temp_62 else _coconut_match_temp_62  # type: _coconut_matched_fields  #124 (line in Coconut source)
                            if _coconut_match_temp_63 is not None:  #124 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types)):  #124 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case EvKey(KChar("u"), (MCtrl(),))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #124 (line in Coconut source)
            return _coconut_tail_call_of(listMoveByPages)(-0.5)  #124 (line in Coconut source)
    return _coconut_tail_call_of(fallback)(event)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleListEventVi)  #107 (line in Coconut source)


@do  #128 (line in Coconut source)
@_coconut_lazy_annotated  #129 (line in Coconut source)
async def listMoveByPages(pages: float) -> EventM[T.Any, List[T.Any, T.Any], Unit]:  #129 (line in Coconut source)
    """listMoveByPages :: (Foldable t, Splittable t, Ord n, RealFrac m) => m -> EventM n (GenericList n t e) ()"""  #130 (line in Coconut source)
    entries: List[T.Any, T.Any] = await get  #131 (line in Coconut source)
    _coconut_case_match_to_2 = await lookupViewport(entries.listName)  #132 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #133 (line in Coconut source)
        _coconut_match_set_name_vp = _coconut.unmatched  #133 (line in Coconut source)
        vp = _coconut.unmatched  #133 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #133 (line in Coconut source)
        _coconut_match_temp_64 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut_match_temp_64 is not None:  #133 (line in Coconut source)
            _coconut_match_set_name_vp = _coconut_match_temp_64[0]  #133 (line in Coconut source)
            _coconut_case_match_check_2 = True  #133 (line in Coconut source)
    if _coconut_case_match_check_2:  #133 (line in Coconut source)
        vp = _coconut_match_set_name_vp  #133 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #133 (line in Coconut source)
        return _modified(  #134 (line in Coconut source)
            _coconut_partial(listMoveBy, round(pages * vp.vpSize[1] / entries.listItemHeight)))  #135 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #137 (line in Coconut source)
        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #137 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #137 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #137 (line in Coconut source)
                _coconut_case_match_check_2 = True  #137 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #137 (line in Coconut source)
            return pure(())  #138 (line in Coconut source)


    #: listMovePageUp, listMovePageDown :: (Foldable t, Splittable t, Ord n) => EventM n (GenericList n t e) ()
    if _coconut_case_match_check_2 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #132 (line in Coconut source)
                _coconut.match_already_handled()  #132 (line in Coconut source)
            else:  #132 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #132 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #132 (line in Coconut source)


listMovePageUp: EventM[T.Any, List[T.Any, T.Any], Unit] = listMoveByPages(-1)  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
listMovePageDown: EventM[T.Any, List[T.Any, T.Any], Unit] = listMoveByPages(1)  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


# Moving:


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def listMoveTo(position: int, entries: List[_coconut_typevar_N_2, _coconut_typevar_E_2]) -> List[_coconut_typevar_N_2, _coconut_typevar_E_2]:  #149 (line in Coconut source)
    """listMoveTo :: (Foldable t, Splittable t) => Int -> GenericList n t e -> GenericList n t e -- or from the end, if it's negative"""  #150 (line in Coconut source)
    _coconut_where_size_0 = len(entries.listElements)  #154 (line in Coconut source)


    return _coconut_tail_call_of(entries._replace)(listSelected=Just(  #151 (line in Coconut source)
        clamp(0, _coconut_where_size_0 - 1, _coconut_where_size_0 + position if position < 0 else position)  #152 (line in Coconut source)
        ) if _coconut_where_size_0 else nothing)  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMoveTo)  #149 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def listMoveBy(amount: int, entries: List[_coconut_typevar_N_3, _coconut_typevar_E_3]) -> List[_coconut_typevar_N_3, _coconut_typevar_E_3]:  #157 (line in Coconut source)
    """listMoveBy :: (Foldable t, Splittable t) => Int -> GenericList n t e -> GenericList n t e"""  #158 (line in Coconut source)
    _coconut_where_size_1 = len(entries.listElements)  #168 (line in Coconut source)


    _coconut_case_match_to_3 = entries.listSelected  #159 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #160 (line in Coconut source)
        _coconut_match_set_name_i = _coconut.unmatched  #160 (line in Coconut source)
        i = _coconut.unmatched  #160 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #160 (line in Coconut source)
        _coconut_match_temp_66 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        if _coconut_match_temp_66 is not None:  #160 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_66[0]  #160 (line in Coconut source)
            _coconut_case_match_check_3 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_3:  #160 (line in Coconut source)
        i = _coconut_match_set_name_i  #160 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #160 (line in Coconut source)
        return _coconut_tail_call_of(listMoveTo)(  #160 (line in Coconut source)
            (i + amount) % max(1, _coconut_where_size_1) if entries.listScrollWrap else max(  #161 (line in Coconut source)
                0, i + amount),  #162 (line in Coconut source)
            entries)  #164 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #166 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #166 (line in Coconut source)
            _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
            if _coconut_match_temp_67 is not None:  #166 (line in Coconut source)
                _coconut_case_match_check_3 = True  #166 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #166 (line in Coconut source)
            return _coconut_tail_call_of(listMoveTo)(0 if amount > 0 else max(0, _coconut_where_size_1 - 1), entries)  #166 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #159 (line in Coconut source)
                _coconut.match_already_handled()  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #159 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #159 (line in Coconut source)

    raise _coconut_MatchError('match entries.listSelected:', _coconut_case_match_to_3)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMoveBy)  #157 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def listMoveUp(entries: List[_coconut_typevar_N_4, _coconut_typevar_E_4]) -> List[_coconut_typevar_N_4, _coconut_typevar_E_4]:  #171 (line in Coconut source)
    """listMoveUp :: (Foldable t, Splittable t) => GenericList n t e -> GenericList n t e"""  #172 (line in Coconut source)
    return _coconut_tail_call_of(listMoveBy)(-1, entries)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMoveUp)  #171 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def listMoveDown(entries: List[_coconut_typevar_N_5, _coconut_typevar_E_5]) -> List[_coconut_typevar_N_5, _coconut_typevar_E_5]:  #176 (line in Coconut source)
    """listMoveDown :: (Foldable t, Splittable t) => GenericList n t e -> GenericList n t e"""  #177 (line in Coconut source)
    return _coconut_tail_call_of(listMoveBy)(1, entries)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMoveDown)  #176 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def listMoveToBeginning(entries: List[_coconut_typevar_N_6, _coconut_typevar_E_6]) -> List[_coconut_typevar_N_6, _coconut_typevar_E_6]:  #181 (line in Coconut source)
    """listMoveToBeginning :: (Foldable t, Splittable t) => GenericList n t e -> GenericList n t e"""  #182 (line in Coconut source)
    return _coconut_tail_call_of(listMoveTo)(0, entries)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMoveToBeginning)  #181 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def listMoveToEnd(entries: List[_coconut_typevar_N_7, _coconut_typevar_E_7]) -> List[_coconut_typevar_N_7, _coconut_typevar_E_7]:  #186 (line in Coconut source)
    """listMoveToEnd :: (Foldable t, Splittable t) => GenericList n t e -> GenericList n t e"""  #187 (line in Coconut source)
    return _coconut_tail_call_of(listMoveTo)(max(0, len(entries.listElements) - 1), entries)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMoveToEnd)  #186 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def listMoveToElement(element: _coconut_typevar_E_8, entries: List[_coconut_typevar_N_8, _coconut_typevar_E_8]) -> List[_coconut_typevar_N_8, _coconut_typevar_E_8]:  #191 (line in Coconut source)
    """listMoveToElement :: (Eq e, …) => e -> GenericList n t e -> GenericList n t e"""  #192 (line in Coconut source)
    return _coconut_tail_call_of(listFindBy)((_coconut_complex_partial(_coconut.operator.eq, {1: element}, 2, ())), entries._replace(listSelected=nothing))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMoveToElement)  #191 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #196 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #196 (line in Coconut source)

def listFindBy(p: _coconut.typing.Callable[[_coconut_typevar_E_9], bool], entries: List[_coconut_typevar_N_9, _coconut_typevar_E_9]) -> List[_coconut_typevar_N_9, _coconut_typevar_E_9]:  #196 (line in Coconut source)
    """
    listFindBy :: (Foldable t, Splittable t) => (e -> Bool) -> GenericList n t e -> GenericList n t e
    -- the next one after what's selected, or from the start if there isn't one
    """  #200 (line in Coconut source)
    _coconut_where_start_0 = fromMaybe(-1, entries.listSelected) + 1  #206 (line in Coconut source)
    _coconut_where_size_2 = len(entries.listElements)  #207 (line in Coconut source)


    return next((  #201 (line in Coconut source)
        entries._replace(listSelected=Just(n))  #202 (line in Coconut source)
        for n in _coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in (lambda: range(_coconut_where_start_0, _coconut_where_size_2), lambda: range(0, min(_coconut_where_start_0, _coconut_where_size_2))))  #203 (line in Coconut source)
        if p(entries.listElements[n]))  #204 (line in Coconut source)
        , entries)  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFindBy)  #196 (line in Coconut source)


_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #210 (line in Coconut source)

def listFindFirst(p: _coconut.typing.Callable[[_coconut_typevar_E_10], bool], entries: List[_coconut_typevar_N_10, _coconut_typevar_E_10]) -> Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_E_10])]:  #210 (line in Coconut source)
    """listFindFirst :: (e -> Bool) -> GenericList n t e -> Maybe (Int, e)"""  #211 (line in Coconut source)
    return next((Just((n, x)) for n, x in enumerate(entries.listElements) if p(x)), nothing)  #212 (line in Coconut source)


# Looking at it, and changing it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFindFirst)  #210 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def listSelectedElement(entries: List[_coconut_typevar_N_11, _coconut_typevar_E_11]) -> Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_E_11])]:  #218 (line in Coconut source)
    """listSelectedElement :: GenericList n t e -> Maybe (Int, e)"""  #219 (line in Coconut source)
    _coconut_case_match_to_4 = entries.listSelected  #220 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_match_set_name_i = _coconut.unmatched  #221 (line in Coconut source)
        i = _coconut.unmatched  #221 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #221 (line in Coconut source)
        _coconut_match_temp_68 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        if _coconut_match_temp_68 is not None:  #221 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_68[0]  #221 (line in Coconut source)
            _coconut_case_match_check_4 = True  #221 (line in Coconut source)
    if _coconut_case_match_check_4:  #221 (line in Coconut source)
        i = _coconut_match_set_name_i  #221 (line in Coconut source)
    if _coconut_case_match_check_4 and not (i < len(entries.listElements)):  #221 (line in Coconut source)
        _coconut_case_match_check_4 = False  #221 (line in Coconut source)

    if _coconut_case_match_check_4 is True:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            assert i < len(entries.listElements)  #221 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #221 (line in Coconut source)
            (i, entries.listElements[i]))  #222 (line in Coconut source)
    return nothing  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSelectedElement)  #218 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _on_selected(func: _coconut.typing.Callable[[T.Any], T.Any], entries: List[T.Any, T.Any]) -> T.Any:  #227 (line in Coconut source)
    _coconut_case_match_to_5 = entries.listSelected  #228 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #229 (line in Coconut source)
    if TYPE_CHECKING:  #229 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #229 (line in Coconut source)
        _coconut_match_set_name_i = _coconut.unmatched  #229 (line in Coconut source)
        i = _coconut.unmatched  #229 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #229 (line in Coconut source)
        _coconut_match_temp_69 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        if _coconut_match_temp_69 is not None:  #229 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_69[0]  #229 (line in Coconut source)
            _coconut_case_match_check_5 = True  #229 (line in Coconut source)
    if _coconut_case_match_check_5:  #229 (line in Coconut source)
        i = _coconut_match_set_name_i  #229 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #229 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #229 (line in Coconut source)
            lambda xs: entries._replace(listElements=xs),  #230 (line in Coconut source)
            ix(i)(func)(entries.listElements))  #229 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #232 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #232 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #232 (line in Coconut source)
                _coconut_case_match_check_5 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #232 (line in Coconut source)
            return _coconut_tail_call_of(pure)(entries)  #232 (line in Coconut source)


    #: listSelectedElementL :: Traversal' (GenericList n t e) e
    if _coconut_case_match_check_5 is False:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #228 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #228 (line in Coconut source)
                _coconut.match_already_handled()  #228 (line in Coconut source)
            else:  #228 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #228 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #228 (line in Coconut source)

    raise _coconut_MatchError('match entries.listSelected:', _coconut_case_match_to_5)  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_selected)  #227 (line in Coconut source)


listSelectedElementL: Traversal = traversal(_on_selected)  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #239 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def listModify(func: _coconut.typing.Callable[[_coconut_typevar_E_12], _coconut_typevar_E_12], entries: List[_coconut_typevar_N_12, _coconut_typevar_E_12]) -> List[_coconut_typevar_N_12, _coconut_typevar_E_12]:  #239 (line in Coconut source)
    """listModify :: (e -> e) -> GenericList n t e -> GenericList n t e -- the one that's selected"""  #240 (line in Coconut source)
    _coconut_case_match_to_6 = listSelectedElement(entries)  #241 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #242 (line in Coconut source)
    if TYPE_CHECKING:  #242 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #242 (line in Coconut source)
        _coconut_match_set_name_i = _coconut.unmatched  #242 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #242 (line in Coconut source)
        i = _coconut.unmatched  #242 (line in Coconut source)
        x = _coconut.unmatched  #242 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #242 (line in Coconut source)
        _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        if _coconut_match_temp_71 is not None:  #242 (line in Coconut source)
            _coconut_match_temp_72 = _coconut_match_temp_71[0]  #242 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_72, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_72) == 2):  #242 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_72[0]  #242 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72[1]  #242 (line in Coconut source)
                _coconut_case_match_check_6 = True  #242 (line in Coconut source)
    if _coconut_case_match_check_6:  #242 (line in Coconut source)
        i = _coconut_match_set_name_i  #242 (line in Coconut source)
        x = _coconut_match_set_name_x  #242 (line in Coconut source)
    if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types)):  #242 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #242 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #242 (line in Coconut source)
        return _coconut_tail_call_of(entries._replace)(  #242 (line in Coconut source)
            listElements=(  #243 (line in Coconut source)
                *entries.listElements[:i], func(x), *entries.listElements[i + 1:]))  #244 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #247 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #247 (line in Coconut source)
            _coconut_match_temp_73 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #247 (line in Coconut source)
            if _coconut_match_temp_73 is not None:  #247 (line in Coconut source)
                _coconut_case_match_check_6 = True  #247 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #247 (line in Coconut source)
            return entries  #247 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #241 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #241 (line in Coconut source)
                _coconut.match_already_handled()  #241 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #241 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #241 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_6))[0]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #241 (line in Coconut source)
                    _coconut.match_already_handled()  #241 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #241 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #241 (line in Coconut source)
            else:  #241 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #241 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #241 (line in Coconut source)

    raise _coconut_MatchError('match listSelectedElement(entries):', _coconut_case_match_to_6)  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listModify)  #239 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def listInsert(position: int, element: _coconut_typevar_E_13, entries: List[_coconut_typevar_N_13, _coconut_typevar_E_13]) -> List[_coconut_typevar_N_13, _coconut_typevar_E_13]:  #250 (line in Coconut source)
    """listInsert :: Int -> e -> GenericList n t e -> GenericList n t e -- what was selected still is"""  #251 (line in Coconut source)
    _coconut_where_xs_0 = entries.listElements  #260 (line in Coconut source)
    _coconut_where_at_0 = max(0, position)  #261 (line in Coconut source)


    return _coconut_tail_call_of(entries._replace)(  #252 (line in Coconut source)
        listElements=(*_coconut_where_xs_0[:_coconut_where_at_0], element, *_coconut_where_xs_0[_coconut_where_at_0:]),  #253 (line in Coconut source)
        listSelected=Just(  #254 (line in Coconut source)
            fromMaybe(  #255 (line in Coconut source)
                0, entries.listSelected.__fmap__(lambda i: i + 1 if position <= i else i))))  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listInsert)  #250 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def listRemove(position: int, entries: List[_coconut_typevar_N_14, _coconut_typevar_E_14]) -> List[_coconut_typevar_N_14, _coconut_typevar_E_14]:  #264 (line in Coconut source)
    """listRemove :: Int -> GenericList n t e -> GenericList n t e -- if there's one there"""  #265 (line in Coconut source)
    xs = entries.listElements  #266 (line in Coconut source)
    if not 0 <= position < len(xs):  #267 (line in Coconut source)
        return entries  #268 (line in Coconut source)
    rest = xs[:position] + xs[position + 1:]  #269 (line in Coconut source)
    selected = fromMaybe(0, entries.listSelected.__fmap__(  #270 (line in Coconut source)
        lambda i: 0 if position == 0 else i - 1 if position <= i else i))  #271 (line in Coconut source)
    return _coconut_tail_call_of(entries._replace)(  #273 (line in Coconut source)
        listElements=rest, listSelected=Just(selected) if rest else nothing)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listRemove)  #264 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #278 (line in Coconut source)
_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #278 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #278 (line in Coconut source)

def listReplace(  #278 (line in Coconut source)
    elements: _coconut.typing.Iterable[_coconut_typevar_F_0],  #279 (line in Coconut source)
    selected: Maybe[int],  #280 (line in Coconut source)
    entries: List[_coconut_typevar_N_15, _coconut_typevar_E_15]  #281 (line in Coconut source)
    ) -> List[_coconut_typevar_N_15, _coconut_typevar_F_0]:  #282 (line in Coconut source)
    """
    listReplace :: t e -> Maybe Int -> GenericList n t e -> GenericList n t e
    -- all of them, and which is selected; the first, if there isn't one there
    """  #286 (line in Coconut source)
    _coconut_where_xs_1 = tuple(elements)  #294 (line in Coconut source)


    return List(  #287 (line in Coconut source)
        _coconut_where_xs_1,  #288 (line in Coconut source)
        selected.__fmap__(lambda i: i if 0 <= i < len(_coconut_where_xs_1) else 0) if _coconut_where_xs_1 else nothing,  #289 (line in Coconut source)
        entries.listName,  #290 (line in Coconut source)
        entries.listItemHeight,  #291 (line in Coconut source)
        entries.listScrollWrap)  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listReplace)  #278 (line in Coconut source)


_coconut_typevar_N_16 = _coconut.typing.TypeVar("_coconut_typevar_N_16", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def listClear(entries: List[_coconut_typevar_N_16, _coconut_typevar_E_16]) -> List[_coconut_typevar_N_16, _coconut_typevar_E_16]:  #297 (line in Coconut source)
    """listClear :: Monoid (t e) => GenericList n t e -> GenericList n t e"""  #298 (line in Coconut source)
    return _coconut_tail_call_of(entries._replace)(listElements=(), listSelected=nothing)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listClear)  #297 (line in Coconut source)


_coconut_typevar_N_17 = _coconut.typing.TypeVar("_coconut_typevar_N_17", infer_variance=True)  #302 (line in Coconut source)
_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def listReverse(entries: List[_coconut_typevar_N_17, _coconut_typevar_E_17]) -> List[_coconut_typevar_N_17, _coconut_typevar_E_17]:  #302 (line in Coconut source)
    """listReverse :: Reversible t => GenericList n t e -> GenericList n t e -- what was selected still is"""  #303 (line in Coconut source)
    return _coconut_tail_call_of(entries._replace)(  #304 (line in Coconut source)
        listElements=entries.listElements[::-1],  #305 (line in Coconut source)
        listSelected=entries.listSelected.__fmap__(  #306 (line in Coconut source)
            lambda i: len(entries.listElements) - 1 - i))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listReverse)  #302 (line in Coconut source)


_coconut_typevar_N_18 = _coconut.typing.TypeVar("_coconut_typevar_N_18", infer_variance=True)  #312 (line in Coconut source)
_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def setScrollWrap(wrap: bool, entries: List[_coconut_typevar_N_18, _coconut_typevar_E_18]) -> List[_coconut_typevar_N_18, _coconut_typevar_E_18]:  #312 (line in Coconut source)
    """setScrollWrap :: Bool -> GenericList n t e -> GenericList n t e -- does moving past the end go to the start?"""  #313 (line in Coconut source)
    return _coconut_tail_call_of(entries._replace)(listScrollWrap=wrap)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setScrollWrap)  #312 (line in Coconut source)


def getScrollWrap(entries: List[T.Any, T.Any]) -> bool:  #317 (line in Coconut source)
    """getScrollWrap :: GenericList n t e -> Bool"""  #318 (line in Coconut source)
    return entries.listScrollWrap  #319 (line in Coconut source)


# Drawing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getScrollWrap)  #317 (line in Coconut source)


_coconut_typevar_N_19 = _coconut.typing.TypeVar("_coconut_typevar_N_19", infer_variance=True)  #325 (line in Coconut source)
_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def renderList(  #325 (line in Coconut source)
    draw: _coconut.typing.Callable[[bool, _coconut_typevar_E_19], Widget[_coconut_typevar_N_19]],  #326 (line in Coconut source)
    focused: bool,  #327 (line in Coconut source)
    entries: List[_coconut_typevar_N_19, _coconut_typevar_E_19]  #328 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_19]:  #329 (line in Coconut source)
    """
    renderList :: (Traversable t, Splittable t, Ord n, Show n) =>
        (Bool -> e -> Widget n) -> Bool -> GenericList n t e -> Widget n
    -- from how to draw an element, and if it's selected; each is as tall as
    --  the list was made with, and only those that can be seen are drawn
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(renderListWithIndex)(lambda _, selected, x: draw(selected, x), focused, entries)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderList)  #325 (line in Coconut source)


_coconut_typevar_N_20 = _coconut.typing.TypeVar("_coconut_typevar_N_20", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def renderListWithIndex(  #339 (line in Coconut source)
    draw: _coconut.typing.Callable[[int, bool, _coconut_typevar_E_20], Widget[_coconut_typevar_N_20]],  #340 (line in Coconut source)
    focused: bool,  #341 (line in Coconut source)
    entries: List[_coconut_typevar_N_20, _coconut_typevar_E_20]  #342 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_20]:  #343 (line in Coconut source)
    """renderListWithIndex :: (Int -> Bool -> e -> Widget n) -> Bool -> GenericList n t e -> Widget n"""  #344 (line in Coconut source)
    height = entries.listItemHeight  #345 (line in Coconut source)
    selected = fromMaybe(-1, entries.listSelected)  #346 (line in Coconut source)
    chosen_attr = listSelectedFocusedAttr if focused else listSelectedAttr  #347 (line in Coconut source)

    @_coconut_tco  #349 (line in Coconut source)
    def draw_one(n: int, x: _coconut_typevar_E_20) -> Widget[_coconut_typevar_N_20]:  #349 (line in Coconut source)
        if n == selected:  #351 (line in Coconut source)
            return _coconut_tail_call_of(visible)(withDefAttr(chosen_attr, draw(n, True, x)))  #350 (line in Coconut source)
        return _coconut_tail_call_of(draw)(n, False, x)  #352 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw_one, None, lambda: {"int": lambda: int, "_coconut_typevar_E_20": lambda: _coconut_typevar_E_20, "Widget": lambda: Widget, "_coconut_typevar_N_20": lambda: _coconut_typevar_N_20})  #349 (line in Coconut source)


    @_coconut_tco  #355 (line in Coconut source)
    def draw_all(  #355 (line in Coconut source)
        context: Context[_coconut_typevar_N_20],  #356 (line in Coconut source)
        state: RenderState[_coconut_typevar_N_20]) -> (  #357 (line in Coconut source)
        _coconut.typing.Tuple[Result[_coconut_typevar_N_20], RenderState[_coconut_typevar_N_20]]):  #358 (line in Coconut source)
        fits = -(-context.availHeight // height)  #359 (line in Coconut source)
        start = max(0, max(0, selected) - fits + 1)  #360 (line in Coconut source)
        shown = [  #361 (line in Coconut source)
            draw_one(start + k, x)  #362 (line in Coconut source)
            for k, x in enumerate(entries.listElements[start:start + fits * 2])]  #363 (line in Coconut source)
        return _coconut_tail_call_of(viewport(entries.listName, Vertical(), padTop(Pad(start * height), vBox(shown))).render.run)(  #365 (line in Coconut source)
            context, state)  #366 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw_all, None,  #355 (line in Coconut source)
        lambda: {"Context": lambda: Context, "_coconut_typevar_N_20": lambda: _coconut_typevar_N_20, "RenderState": lambda: RenderState,  #356 (line in Coconut source)
        "_coconut": lambda: _coconut, "Result": lambda: Result})  #358 (line in Coconut source)


    return _coconut_tail_call_of(withDefAttr)(listAttr, Widget(Greedy(), Greedy(), RenderM(draw_all)))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderListWithIndex)  #339 (line in Coconut source)


__all__ = [  #372 (line in Coconut source)
    "List",  #373 (line in Coconut source)
    "listElementsL",  #374 (line in Coconut source)
    "listSelectedL",  #375 (line in Coconut source)
    "listNameL",  #376 (line in Coconut source)
    "listItemHeightL",  #377 (line in Coconut source)
    "listScrollWrapL",  #378 (line in Coconut source)
    "listAttr",  #379 (line in Coconut source)
    "listSelectedAttr",  #380 (line in Coconut source)
    "listSelectedFocusedAttr",  #381 (line in Coconut source)
    "list_",  #382 (line in Coconut source)
    "handleListEvent",  #383 (line in Coconut source)
    "handleListEventVi",  #384 (line in Coconut source)
    "listMoveByPages",  #385 (line in Coconut source)
    "listMovePageUp",  #386 (line in Coconut source)
    "listMovePageDown",  #387 (line in Coconut source)
    "listMoveTo",  #388 (line in Coconut source)
    "listMoveBy",  #389 (line in Coconut source)
    "listMoveUp",  #390 (line in Coconut source)
    "listMoveDown",  #391 (line in Coconut source)
    "listMoveToBeginning",  #392 (line in Coconut source)
    "listMoveToEnd",  #393 (line in Coconut source)
    "listMoveToElement",  #394 (line in Coconut source)
    "listFindBy",  #395 (line in Coconut source)
    "listFindFirst",  #396 (line in Coconut source)
    "listSelectedElement",  #397 (line in Coconut source)
    "listSelectedElementL",  #398 (line in Coconut source)
    "listModify",  #399 (line in Coconut source)
    "listInsert",  #400 (line in Coconut source)
    "listRemove",  #401 (line in Coconut source)
    "listReplace",  #402 (line in Coconut source)
    "listClear",  #403 (line in Coconut source)
    "listReverse",  #404 (line in Coconut source)
    "setScrollWrap",  #405 (line in Coconut source)
    "getScrollWrap",  #406 (line in Coconut source)
    "renderList",  #407 (line in Coconut source)
    "renderListWithIndex"]  #408 (line in Coconut source)
