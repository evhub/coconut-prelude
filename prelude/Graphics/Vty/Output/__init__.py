#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbdba057f

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Graphics/Vty/Output/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Output: where pictures go. An Output is what a terminal can do;
only the lines that have changed since the last picture are written.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.IORef import IORef  #12 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #13 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Default  #13 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import FixedAttr  #13 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import MaybeDefault  #13 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import SetTo  #13 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import defaultStyleMask  #13 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color240  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode16  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode240  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode8  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import FullColor  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ISOColor  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import NoColor  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import RGBColor  #21 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import color240  #21 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import DisplayAttrDiff  #34 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import displayAttrDiffs  #34 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import fixDisplayAttr  #34 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #39 (line in Coconut source)
from prelude.Graphics.Vty.Picture import AbsoluteCursor  #40 (line in Coconut source)
from prelude.Graphics.Vty.Picture import Cursor  #40 (line in Coconut source)
from prelude.Graphics.Vty.Picture import CursorAt  #40 (line in Coconut source)
from prelude.Graphics.Vty.Picture import NoCursor  #40 (line in Coconut source)
from prelude.Graphics.Vty.Picture import Picture  #40 (line in Coconut source)
from prelude.Graphics.Vty.Picture import PositionOnly  #40 (line in Coconut source)
from prelude.Graphics.Vty.PictureToSpans import displayOpsForPic  #48 (line in Coconut source)
from prelude.Graphics.Vty.Span import DisplayOps  #49 (line in Coconut source)
from prelude.Graphics.Vty.Span import RowEnd  #49 (line in Coconut source)
from prelude.Graphics.Vty.Span import Skip  #49 (line in Coconut source)
from prelude.Graphics.Vty.Span import SpanOp  #49 (line in Coconut source)
from prelude.Graphics.Vty.Span import SpanOps  #49 (line in Coconut source)
from prelude.Graphics.Vty.Span import TextSpan  #49 (line in Coconut source)
from prelude.Graphics.Vty.Span import columnsToCharOffset  #49 (line in Coconut source)
from prelude.Graphics.Vty.Span import spanOpHasWidth  #49 (line in Coconut source)


class _coconut_union_Mode(_coconut.union_base):  #61 (line in Coconut source)
    """
    data Mode = Mouse | BracketedPaste | Focus | Hyperlink
    -- what can be turned on: events for the mouse, for text that's pasted,
    --  and for the terminal's window becoming the active one, and links
    """  #66 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Mouse], _coconut.typing.Type[BracketedPaste], _coconut.typing.Type[Focus], _coconut.typing.Type[Hyperlink]], ...]]'  #61 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mode]]'  #61 (line in Coconut source)
    else:  #61 (line in Coconut source)
        _coconut_union_variants = ('Mouse', 'BracketedPaste', 'Focus', 'Hyperlink')  #61 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Mode'))(_coconut_union_Mode)  #61 (line in Coconut source)
class Mouse(_coconut_union_Mode, _coconut.collections.namedtuple("Mouse", ()), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ()  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)

class BracketedPaste(_coconut_union_Mode, _coconut.collections.namedtuple("BracketedPaste", ()), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ()  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

class Focus(_coconut_union_Mode, _coconut.collections.namedtuple("Focus", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

class Hyperlink(_coconut_union_Mode, _coconut.collections.namedtuple("Hyperlink", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)



if TYPE_CHECKING:  #61 (line in Coconut source)
    Mode = Mouse | BracketedPaste | Focus | Hyperlink  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    _coconut_union_Mode.__union_variants__ = (Mouse, BracketedPaste, Focus, Hyperlink)  #61 (line in Coconut source)
    _coconut_union_Mode.__union__ = _coconut_union_Mode  #61 (line in Coconut source)
    Mode = _coconut_union_Mode  #61 (line in Coconut source)

class AssumedState(_coconut.typing.NamedTuple("AssumedState", [("prevFattr", 'Maybe[FixedAttr]'), ("prevOutputOps", 'Maybe[DisplayOps]')])):  #73 (line in Coconut source)
    """
    data AssumedState = AssumedState {prevFattr :: Maybe FixedAttr, prevOutputOps :: Maybe DisplayOps}
    -- what's on the screen now
    """  #77 (line in Coconut source)


#: initialAssumedState :: AssumedState
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('prevFattr', 'prevOutputOps')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        prevFattr: Maybe[FixedAttr]  #73 (line in Coconut source)
        prevOutputOps: Maybe[DisplayOps]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prevFattr, prevOutputOps,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prevFattr', 'prevOutputOps'))  #73 (line in Coconut source)

initialAssumedState = AssumedState(nothing, nothing)  #81 (line in Coconut source)


class Output(_coconut.typing.NamedTuple("Output", [("terminalID", 'str'), ("releaseTerminal", 'IO[Unit]'), ("reserveDisplay", 'IO[Unit]'), ("releaseDisplay", 'IO[Unit]'), ("setDisplayBounds", '_coconut.typing.Callable[[DisplayRegion], IO[Unit]]'), ("displayBounds", 'IO[DisplayRegion]'), ("outputByteBuffer", '_coconut.typing.Callable[[bytes], IO[Unit]]'), ("supportsCursorVisibility", 'bool'), ("supportsMode", '_coconut.typing.Callable[[Mode], bool]'), ("setMode", '_coconut.typing.Callable[[Mode, bool], IO[Unit]]'), ("getModeStatus", '_coconut.typing.Callable[[Mode], IO[bool]]'), ("assumedStateRef", 'IORef[AssumedState]'), ("mkDisplayContext", '_coconut.typing.Callable[[T.Any, DisplayRegion], IO[T.Any]]'), ("ringTerminalBell", 'IO[Unit]'), ("supportsBell", 'IO[bool]'), ("supportsItalics", 'IO[bool]'), ("supportsStrikethrough", 'IO[bool]'), ("outputColorMode", 'ColorMode'), ("setOutputWindowTitle", '_coconut.typing.Callable[[str], IO[Unit]]')])):  #84 (line in Coconut source)
    """
    data Output = Output {terminalID :: String, releaseTerminal, reserveDisplay, releaseDisplay :: IO (),
        setDisplayBounds :: (Int, Int) -> IO (), displayBounds :: IO DisplayRegion,
        outputByteBuffer :: ByteString -> IO (), supportsCursorVisibility :: Bool, supportsMode :: Mode -> Bool,
        setMode :: Mode -> Bool -> IO (), getModeStatus :: Mode -> IO Bool, …}
    """  #110 (line in Coconut source)

    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('terminalID', 'releaseTerminal', 'reserveDisplay', 'releaseDisplay', 'setDisplayBounds', 'displayBounds', 'outputByteBuffer', 'supportsCursorVisibility', 'supportsMode', 'setMode', 'getModeStatus', 'assumedStateRef', 'mkDisplayContext', 'ringTerminalBell', 'supportsBell', 'supportsItalics', 'supportsStrikethrough', 'outputColorMode', 'setOutputWindowTitle')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        terminalID: str  #84 (line in Coconut source)
        releaseTerminal: IO[Unit]  #84 (line in Coconut source)
        reserveDisplay: IO[Unit]  #84 (line in Coconut source)
        releaseDisplay: IO[Unit]  #84 (line in Coconut source)
        setDisplayBounds: _coconut.typing.Callable[[DisplayRegion], IO[Unit]]  #84 (line in Coconut source)
        displayBounds: IO[DisplayRegion]  #84 (line in Coconut source)
        outputByteBuffer: _coconut.typing.Callable[[bytes], IO[Unit]]  #84 (line in Coconut source)
        supportsCursorVisibility: bool  #84 (line in Coconut source)
        supportsMode: _coconut.typing.Callable[[Mode], bool]  #84 (line in Coconut source)
        setMode: _coconut.typing.Callable[[Mode, bool], IO[Unit]]  #84 (line in Coconut source)
        getModeStatus: _coconut.typing.Callable[[Mode], IO[bool]]  #84 (line in Coconut source)
        assumedStateRef: IORef[AssumedState]  #84 (line in Coconut source)
        mkDisplayContext: _coconut.typing.Callable[[T.Any, DisplayRegion], IO[T.Any]]  #84 (line in Coconut source)
        ringTerminalBell: IO[Unit]  #84 (line in Coconut source)
        supportsBell: IO[bool]  #84 (line in Coconut source)
        supportsItalics: IO[bool]  #84 (line in Coconut source)
        supportsStrikethrough: IO[bool]  #84 (line in Coconut source)
        outputColorMode: ColorMode  #84 (line in Coconut source)
        setOutputWindowTitle: _coconut.typing.Callable[[str], IO[Unit]]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (terminalID, releaseTerminal, reserveDisplay, releaseDisplay, setDisplayBounds, displayBounds, outputByteBuffer, supportsCursorVisibility, supportsMode, setMode, getModeStatus, assumedStateRef, mkDisplayContext, ringTerminalBell, supportsBell, supportsItalics, supportsStrikethrough, outputColorMode, setOutputWindowTitle,) = _coconut.data_field_getters(19)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

    def __repr__(self) -> str:  #112 (line in Coconut source)
        return f"<Output {self.terminalID}>"  #112 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('terminalID', 'releaseTerminal', 'reserveDisplay', 'releaseDisplay', 'setDisplayBounds', 'displayBounds', 'outputByteBuffer', 'supportsCursorVisibility', 'supportsMode', 'setMode', 'getModeStatus', 'assumedStateRef', 'mkDisplayContext', 'ringTerminalBell', 'supportsBell', 'supportsItalics', 'supportsStrikethrough', 'outputColorMode', 'setOutputWindowTitle'))  #112 (line in Coconut source)

class DisplayContext(_coconut.typing.NamedTuple("DisplayContext", [("contextDevice", 'Output'), ("contextRegion", 'DisplayRegion'), ("writeMoveCursor", '_coconut.typing.Callable[[int, int], bytes]'), ("writeShowCursor", 'bytes'), ("writeHideCursor", 'bytes'), ("writeSetAttr", '_coconut.typing.Callable[[bool, FixedAttr, Attr, DisplayAttrDiff], bytes]'), ("writeDefaultAttr", '_coconut.typing.Callable[[bool], bytes]'), ("writeRowEnd", 'bytes'), ("inlineHack", 'IO[Unit]')])):  #115 (line in Coconut source)
    """
    data DisplayContext = DisplayContext {contextDevice :: Output, contextRegion :: DisplayRegion,
        writeMoveCursor :: Int -> Int -> Write, writeShowCursor, writeHideCursor :: Write,
        writeSetAttr :: Bool -> FixedAttr -> Attr -> DisplayAttrDiff -> Write, writeDefaultAttr :: Bool -> Write,
        writeRowEnd :: Write, inlineHack :: IO ()}
    -- what to write to a terminal of a size; a Write is bytes
    """  #132 (line in Coconut source)

    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('contextDevice', 'contextRegion', 'writeMoveCursor', 'writeShowCursor', 'writeHideCursor', 'writeSetAttr', 'writeDefaultAttr', 'writeRowEnd', 'inlineHack')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        contextDevice: Output  #115 (line in Coconut source)
        contextRegion: DisplayRegion  #115 (line in Coconut source)
        writeMoveCursor: _coconut.typing.Callable[[int, int], bytes]  #115 (line in Coconut source)
        writeShowCursor: bytes  #115 (line in Coconut source)
        writeHideCursor: bytes  #115 (line in Coconut source)
        writeSetAttr: _coconut.typing.Callable[[bool, FixedAttr, Attr, DisplayAttrDiff], bytes]  #115 (line in Coconut source)
        writeDefaultAttr: _coconut.typing.Callable[[bool], bytes]  #115 (line in Coconut source)
        writeRowEnd: bytes  #115 (line in Coconut source)
        inlineHack: IO[Unit]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contextDevice, contextRegion, writeMoveCursor, writeShowCursor, writeHideCursor, writeSetAttr, writeDefaultAttr, writeRowEnd, inlineHack,) = _coconut.data_field_getters(9)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

    def __repr__(self) -> str:  #134 (line in Coconut source)
        return f"<DisplayContext {self.contextRegion}>"  #134 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contextDevice', 'contextRegion', 'writeMoveCursor', 'writeShowCursor', 'writeHideCursor', 'writeSetAttr', 'writeDefaultAttr', 'writeRowEnd', 'inlineHack'))  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def displayContext(output: Output, region: DisplayRegion) -> IO[DisplayContext]:  #137 (line in Coconut source)
    """displayContext :: Output -> DisplayRegion -> IO DisplayContext"""  #138 (line in Coconut source)
    return _coconut_tail_call_of(output.mkDisplayContext)(output, region)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayContext)  #137 (line in Coconut source)


@do  #142 (line in Coconut source)
async def _write(output: Output, what: _coconut.typing.Callable[[DisplayContext], bytes]) -> IO[Unit]:  #143 (line in Coconut source)
    context = await displayContext(output, await output.displayBounds)  #144 (line in Coconut source)
    return output.outputByteBuffer(what(context))  #145 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #142 (line in Coconut source)


@do  #148 (line in Coconut source)
async def setCursorPos(output: Output, x: int, y: int) -> IO[Unit]:  #149 (line in Coconut source)
    """setCursorPos :: Output -> Int -> Int -> IO () -- if it's on the screen"""  #150 (line in Coconut source)
    w, h = await output.displayBounds  #151 (line in Coconut source)
    return (  #152 (line in Coconut source)
        _write(output, lambda c: c.writeMoveCursor(x, y))  #153 (line in Coconut source)
        if 0 <= x < w and 0 <= y < h  #154 (line in Coconut source)
        else pure(()))  #155 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCursorPos)  #148 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def hideCursor(output: Output) -> IO[Unit]:  #159 (line in Coconut source)
    """hideCursor :: Output -> IO ()"""  #160 (line in Coconut source)
    return _coconut_tail_call_of(_write)(output, ((lambda _coconut_obj: _coconut_obj.writeHideCursor) if TYPE_CHECKING else _coconut.operator.attrgetter("writeHideCursor")))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hideCursor)  #159 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def showCursor(output: Output) -> IO[Unit]:  #164 (line in Coconut source)
    """showCursor :: Output -> IO ()"""  #165 (line in Coconut source)
    return _coconut_tail_call_of(_write)(output, ((lambda _coconut_obj: _coconut_obj.writeShowCursor) if TYPE_CHECKING else _coconut.operator.attrgetter("writeShowCursor")))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCursor)  #164 (line in Coconut source)


@do  #169 (line in Coconut source)
async def outputPicture(context: DisplayContext, pic: Picture) -> IO[Unit]:  #170 (line in Coconut source)
    """outputPicture :: DisplayContext -> Picture -> IO () -- writes what isn't on the screen yet"""  #171 (line in Coconut source)
    output = context.contextDevice  #172 (line in Coconut source)
    links = await output.getModeStatus(Hyperlink())  #173 (line in Coconut source)
    state = await readIORef(output.assumedStateRef)  #174 (line in Coconut source)
    ops = displayOpsForPic(pic, context.contextRegion)  #175 (line in Coconut source)
    _coconut_match_result_0: DisplayOps  #176 (line in Coconut source)
    _coconut_case_match_to_0 = state.prevOutputOps  #176 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_match_set_name_shown = _coconut_sentinel  #177 (line in Coconut source)
        shown = _coconut_sentinel  #177 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #177 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #177 (line in Coconut source)
            _coconut_match_set_name_shown = _coconut_match_temp_0[0]  #177 (line in Coconut source)
            _coconut_case_match_check_0 = True  #177 (line in Coconut source)
    if _coconut_case_match_check_0:  #177 (line in Coconut source)
        shown = _coconut_match_set_name_shown  #177 (line in Coconut source)
    if _coconut_case_match_check_0 and not (len(shown) == len(ops) and _across(shown) == _across(ops)):  #177 (line in Coconut source)
        _coconut_case_match_check_0 = False  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            assert len(shown) == len(ops) and _across(shown) == _across(ops)  #177 (line in Coconut source)
        _coconut_match_result_0 = shown  #177 (line in Coconut source)
    else:  #178 (line in Coconut source)
        _coconut_match_result_0 = ()  #178 (line in Coconut source)
    before: DisplayOps = _coconut_match_result_0  #176 (line in Coconut source)

    rows = [  #179 (line in Coconut source)
        _row(links, context, y, row) for y, row in enumerate(ops)  #180 (line in Coconut source)
        if not before or before[y] != row]  #181 (line in Coconut source)
    await output.outputByteBuffer(b"".join([  #183 (line in Coconut source)
        context.writeHideCursor if output.supportsCursorVisibility else b"",  #184 (line in Coconut source)
        *rows,  #185 (line in Coconut source)
        _cursor(context, ops, pic.picCursor) if output.supportsCursorVisibility else b""]))  #186 (line in Coconut source)
    return modifyIORef(output.assumedStateRef, _coconut.operator.methodcaller("_replace", prevOutputOps=Just(ops)))  #188 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputPicture)  #169 (line in Coconut source)


def _across(ops: DisplayOps) -> int:  #191 (line in Coconut source)
    """The width of the screen that these are for."""  #192 (line in Coconut source)
    return sum((n for _, n in _widths(ops[0]))) if ops else 0  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_across)  #191 (line in Coconut source)


def _widths(row: SpanOps) -> T.List[(_coconut.typing.Tuple[int, int])]:  #196 (line in Coconut source)
    return [width for op in row for width in _width(op)]  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_widths)  #196 (line in Coconut source)


def _width(op: SpanOp) -> T.List[(_coconut.typing.Tuple[int, int])]:  #201 (line in Coconut source)
    _coconut_case_match_to_1 = spanOpHasWidth(op)  #202 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #203 (line in Coconut source)
        _coconut_match_set_name_width = _coconut_sentinel  #203 (line in Coconut source)
        width = _coconut_sentinel  #203 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #203 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #203 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_match_temp_1[0]  #203 (line in Coconut source)
            _coconut_case_match_check_1 = True  #203 (line in Coconut source)
    if _coconut_case_match_check_1:  #203 (line in Coconut source)
        width = _coconut_match_set_name_width  #203 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #203 (line in Coconut source)
        return [width,]  #204 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #205 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #205 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #205 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #205 (line in Coconut source)
                _coconut_case_match_check_1 = True  #205 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #205 (line in Coconut source)
            return []  #206 (line in Coconut source)


#: How text looks at the start of a line.
    if _coconut_case_match_check_1 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #202 (line in Coconut source)
                _coconut.match_already_handled()  #202 (line in Coconut source)
            else:  #202 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #202 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #201 (line in Coconut source)


_plain = FixedAttr(defaultStyleMask, nothing, nothing, nothing)  #210 (line in Coconut source)


def _row(links: bool, context: DisplayContext, y: int, row: SpanOps) -> bytes:  #213 (line in Coconut source)
    """Everything to write for one line."""  #214 (line in Coconut source)
    looks = reduce(  #215 (line in Coconut source)
        lambda before, op: [*before, _after(context, before[-1], op)], row, [_plain,])  #216 (line in Coconut source)
    return b"".join([  #218 (line in Coconut source)
        context.writeMoveCursor(0, y),  #219 (line in Coconut source)
        context.writeDefaultAttr(links),  #220 (line in Coconut source)
        *(_span(links, context, before, op) for before, op in zip(looks, row))])  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #213 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _after(context: DisplayContext, before: FixedAttr, op: SpanOp) -> FixedAttr:  #225 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        if _coconut.isinstance(op, TextSpan):  #227 (line in Coconut source)
            attr = _coconut.fields_of(TextSpan)(op)[0]  #227 (line in Coconut source)
            return fixDisplayAttr(  #227 (line in Coconut source)
                before, limitAttrForDisplay(context.contextDevice, attr))  #228 (line in Coconut source)
        return before  #230 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('3 context, before, op', {"context": 'DisplayContext', "before": 'FixedAttr', "op": 'SpanOp', "return": 'FixedAttr'})  #225 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_0:  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #227 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, TextSpan):  #227 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_4[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_0 = True  #227 (line in Coconut source)
            if _coconut_match_check_0:  #227 (line in Coconut source)
                context = _coconut_match_set_name_context  #227 (line in Coconut source)
                before = _coconut_match_set_name_before  #227 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #227 (line in Coconut source)

                return _coconut_tail_call_of(fixDisplayAttr)(  #227 (line in Coconut source)
                    before, limitAttrForDisplay(context.contextDevice, attr))  #228 (line in Coconut source)

        if not _coconut_match_check_0:  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_0 = True  #230 (line in Coconut source)
            if _coconut_match_check_0:  #230 (line in Coconut source)
                before = _coconut_match_set_name_before  #230 (line in Coconut source)

                return before  #230 (line in Coconut source)



        if _coconut_match_check_0 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




if TYPE_CHECKING:  #233 (line in Coconut source)
    def _span(links: bool, context: DisplayContext, before: FixedAttr, op: SpanOp) -> bytes:  #233 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #233 (line in Coconut source)
            if _coconut.isinstance(op, _coconut.unhandled_data_type(TextSpan, 4)[0] or TextSpan) or _coconut.isinstance(op, _coconut.unhandled_data_type(RowEnd, 1)[0] or RowEnd) or _coconut.isinstance(op, _coconut.unhandled_data_type(Skip, 1)[0] or Skip):  #233 (line in Coconut source)
                pass  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(op)  #233 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RowEnd, 'RowEnd', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        if _coconut.isinstance(op, TextSpan):  #235 (line in Coconut source)
            attr = _coconut.fields_of(TextSpan)(op)[0]  #235 (line in Coconut source)
            text = _coconut.fields_of(TextSpan)(op)[3]  #235 (line in Coconut source)
            limited = limitAttrForDisplay(context.contextDevice, attr)  #236 (line in Coconut source)
            changes = displayAttrDiffs(before, fixDisplayAttr(before, limited))  #237 (line in Coconut source)
            return context.writeSetAttr(links, before, limited, changes) + text.encode(  #238 (line in Coconut source)
                "utf-8", "replace")  #239 (line in Coconut source)
        if _coconut.isinstance(op, RowEnd):  #241 (line in Coconut source)
            return (context.writeDefaultAttr(links) + context.writeRowEnd)  #242 (line in Coconut source)
        if _coconut.isinstance(op, Skip):  #244 (line in Coconut source)
            return b""  #244 (line in Coconut source)


        raise _coconut.NotImplementedError  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    @_coconut_match_params('4 links, context, before, op', {"links": 'bool', "context": 'DisplayContext', "before": 'FixedAttr', "op": 'SpanOp', "return": 'bytes'})  #233 (line in Coconut source)
    def _span(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        if not _coconut_match_check_1:  #235 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("links" not in _coconut_match_kwargs) and ("context" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_set_name_links = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[1]  #235 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[2]  #235 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, TextSpan):  #235 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_6[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_6[3]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                links = _coconut_match_set_name_links  #235 (line in Coconut source)
                context = _coconut_match_set_name_context  #235 (line in Coconut source)
                before = _coconut_match_set_name_before  #235 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #235 (line in Coconut source)
                text = _coconut_match_set_name_text  #235 (line in Coconut source)

                limited = limitAttrForDisplay(context.contextDevice, attr)  #236 (line in Coconut source)
                changes = displayAttrDiffs(before, fixDisplayAttr(before, limited))  #237 (line in Coconut source)
                return context.writeSetAttr(links, before, limited, changes) + text.encode(  #238 (line in Coconut source)
                    "utf-8", "replace")  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("links" not in _coconut_match_kwargs) and ("context" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                _coconut_match_set_name_links = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[1]  #241 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, RowEnd):  #241 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, RowEnd, 'RowEnd', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_1 = True  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                links = _coconut_match_set_name_links  #241 (line in Coconut source)
                context = _coconut_match_set_name_context  #241 (line in Coconut source)

                return (context.writeDefaultAttr(links) + context.writeRowEnd)  #242 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            if _coconut_match_args_len == 4:  #244 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Skip):  #244 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_1 = True  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)

                return b""  #244 (line in Coconut source)



        if _coconut_match_check_1 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _span', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)




if TYPE_CHECKING:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    def _cursor(context: DisplayContext, ops: DisplayOps, cursor: Cursor) -> bytes:  #247 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #247 (line in Coconut source)
            if _coconut.isinstance(cursor, _coconut.unhandled_data_type(NoCursor, 0)[0] or NoCursor) or _coconut.isinstance(cursor, _coconut.unhandled_data_type(AbsoluteCursor, 2)[0] or AbsoluteCursor) or _coconut.isinstance(cursor, _coconut.unhandled_data_type(PositionOnly, 3)[0] or PositionOnly) or _coconut.isinstance(cursor, _coconut.unhandled_data_type(CursorAt, 2)[0] or CursorAt):  #247 (line in Coconut source)
                pass  #247 (line in Coconut source)
            else:  #247 (line in Coconut source)
                _coconut.match_must_be_total(cursor)  #247 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, NoCursor, 'NoCursor', 0)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, AbsoluteCursor, 'AbsoluteCursor', 2)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, PositionOnly, 'PositionOnly', 3)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, PositionOnly, 'PositionOnly', 3)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, CursorAt, 'CursorAt', 2)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NoCursor, _coconut.typing.cast(NoCursor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #249 (line in Coconut source)
        if _coconut.is_instance(cursor, _coconut_case_instance_0):  #249 (line in Coconut source)
            return b""  #249 (line in Coconut source)
        if _coconut.isinstance(cursor, AbsoluteCursor):  #250 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(AbsoluteCursor)(cursor)[0]  #250 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(AbsoluteCursor)(cursor)[1]  #250 (line in Coconut source)
            return context.writeShowCursor + _move(  #250 (line in Coconut source)
                context, _coconut_case_x_0, _coconut_case_y_0)  #251 (line in Coconut source)
        if _coconut.isinstance(cursor, PositionOnly) and _coconut.bool():  #253 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(PositionOnly)(cursor)[0]  #253 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.bool) and _coconut_case_item_0 is True  #253 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(PositionOnly)(cursor)[1]  #253 (line in Coconut source)
            _coconut_case_y_1 = _coconut.fields_of(PositionOnly)(cursor)[2]  #253 (line in Coconut source)
            return _move(context, _coconut_case_x_1, _coconut_case_y_1)  #253 (line in Coconut source)
        if _coconut.isinstance(cursor, PositionOnly):  #254 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(PositionOnly)(cursor)[1]  #254 (line in Coconut source)
            _coconut_case_y_2 = _coconut.fields_of(PositionOnly)(cursor)[2]  #254 (line in Coconut source)
            return _move(  #254 (line in Coconut source)
                context, _column(context, ops, _coconut_case_x_2, _coconut_case_y_2), _coconut_case_y_2)  #255 (line in Coconut source)
        if _coconut.isinstance(cursor, CursorAt):  #257 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #257 (line in Coconut source)
            _coconut_case_y_3 = _coconut.fields_of(CursorAt)(cursor)[1]  #257 (line in Coconut source)
            return context.writeShowCursor + _move(  #257 (line in Coconut source)
                context, _column(context, ops, _coconut_case_x_3, _coconut_case_y_3), _coconut_case_y_3)  #258 (line in Coconut source)


        raise _coconut.NotImplementedError  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    @_coconut_match_params('3 context, ops, cursor', {"context": 'DisplayContext', "ops": 'DisplayOps', "cursor": 'Cursor', "return": 'bytes'})  #247 (line in Coconut source)
    def _cursor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        if not _coconut_match_check_2:  #249 (line in Coconut source)
            if _coconut_match_args_len == 3:  #249 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, NoCursor):  #249 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, NoCursor, 'NoCursor', 0)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_2 = True  #249 (line in Coconut source)
            if _coconut_match_check_2:  #249 (line in Coconut source)

                return b""  #249 (line in Coconut source)

        if not _coconut_match_check_2:  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, AbsoluteCursor):  #250 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, AbsoluteCursor, 'AbsoluteCursor', 2)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #250 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_14[1]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_2 = True  #250 (line in Coconut source)
            if _coconut_match_check_2:  #250 (line in Coconut source)
                context = _coconut_match_set_name_context  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)
                y = _coconut_match_set_name_y  #250 (line in Coconut source)

                return context.writeShowCursor + _move(  #250 (line in Coconut source)
                    context, x, y)  #251 (line in Coconut source)

        if not _coconut_match_check_2:  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs):  #253 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, PositionOnly):  #253 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, PositionOnly, 'PositionOnly', 3)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] is True):  #253 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[1]  #253 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_16[2]  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_2 = True  #253 (line in Coconut source)
            if _coconut_match_check_2:  #253 (line in Coconut source)
                context = _coconut_match_set_name_context  #253 (line in Coconut source)
                x = _coconut_match_set_name_x  #253 (line in Coconut source)
                y = _coconut_match_set_name_y  #253 (line in Coconut source)

                return _coconut_tail_call_of(_move)(context, x, y)  #253 (line in Coconut source)

        if not _coconut_match_check_2:  #254 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs) and ("ops" not in _coconut_match_kwargs):  #254 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #254 (line in Coconut source)
                _coconut_match_set_name_ops = _coconut_match_args[1]  #254 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, PositionOnly):  #254 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, PositionOnly, 'PositionOnly', 3)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[1]  #254 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_18[2]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_2 = True  #254 (line in Coconut source)
            if _coconut_match_check_2:  #254 (line in Coconut source)
                context = _coconut_match_set_name_context  #254 (line in Coconut source)
                ops = _coconut_match_set_name_ops  #254 (line in Coconut source)
                x = _coconut_match_set_name_x  #254 (line in Coconut source)
                y = _coconut_match_set_name_y  #254 (line in Coconut source)

                return _coconut_tail_call_of(_move)(  #254 (line in Coconut source)
                    context, _column(context, ops, x, y), y)  #255 (line in Coconut source)

        if not _coconut_match_check_2:  #257 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs) and ("ops" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #257 (line in Coconut source)
                _coconut_match_set_name_ops = _coconut_match_args[1]  #257 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, CursorAt):  #257 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, CursorAt, 'CursorAt', 2)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #257 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_20[1]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_2 = True  #257 (line in Coconut source)
            if _coconut_match_check_2:  #257 (line in Coconut source)
                context = _coconut_match_set_name_context  #257 (line in Coconut source)
                ops = _coconut_match_set_name_ops  #257 (line in Coconut source)
                x = _coconut_match_set_name_x  #257 (line in Coconut source)
                y = _coconut_match_set_name_y  #257 (line in Coconut source)

                return context.writeShowCursor + _move(  #257 (line in Coconut source)
                    context, _column(context, ops, x, y), y)  #258 (line in Coconut source)



        if _coconut_match_check_2 is False:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cursor', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)




def _clamp(last: int, n: int) -> int:  #262 (line in Coconut source)
    return max(0, min(last, n))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clamp)  #262 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _move(context: DisplayContext, x: int, y: int) -> bytes:  #265 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_h_0 = context.contextRegion  #268 (line in Coconut source)


    return _coconut_tail_call_of(context.writeMoveCursor)(  #265 (line in Coconut source)
        _clamp(_coconut_where_w_0 - 1, x), _clamp(_coconut_where_h_0 - 1, y))  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #265 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _column(context: DisplayContext, ops: DisplayOps, x: int, y: int) -> int:  #271 (line in Coconut source)
    """The column of a character of a line."""  #272 (line in Coconut source)
    _coconut_where_w_1, _coconut_where_h_1 = context.contextRegion  #274 (line in Coconut source)


    return _coconut_tail_call_of(_column_of)(_clamp(_coconut_where_w_1 - 1, x), list(ops[_clamp(_coconut_where_h_1 - 1, y)]) if ops else [], 0)  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #271 (line in Coconut source)


if TYPE_CHECKING:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    def _column_of(char: int, row: _coconut.typing.Sequence[SpanOp], column: int) -> int:  #277 (line in Coconut source)

        if _coconut.isinstance(row, _coconut.abc.Sequence) and not _coconut.isinstance(row, (_coconut.str, _coconut.bytes)) and _coconut.len(row) == 0:  #279 (line in Coconut source)
            return column  #279 (line in Coconut source)
        if _coconut.isinstance(row, _coconut.abc.Sequence) and not _coconut.isinstance(row, (_coconut.str, _coconut.bytes)) and _coconut.len(row) >= 1:  #280 (line in Coconut source)
            op = row[0]  # pyright: ignore[reportGeneralTypeIssues]  #280 (line in Coconut source)
            rest = _coconut.list(row)[1:]  #280 (line in Coconut source)
            chars, width = _width(op)[0]  #281 (line in Coconut source)
            return (  #282 (line in Coconut source)
                _column_of(char - chars, rest, column + width) if char > chars  #283 (line in Coconut source)
                else column + (width if char == chars else columnsToCharOffset(char, op)))  #284 (line in Coconut source)


        raise _coconut.NotImplementedError  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    @_coconut_match_params('2 char, row, column', {"char": 'int', "row": '_coconut.typing.Sequence[SpanOp]', "column": 'int', "return": 'int'})  #277 (line in Coconut source)
    def _column_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #277 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #277 (line in Coconut source)
        while True:  #277 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #277 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #277 (line in Coconut source)
            if not _coconut_match_check_3:  #279 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("column" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #279 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("column")  #279 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 0):  #279 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_22  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_3 = True  #279 (line in Coconut source)
                if _coconut_match_check_3:  #279 (line in Coconut source)
                    column = _coconut_match_set_name_column  #279 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #279 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _column_of\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #279 (line in Coconut source)

                    return column  #279 (line in Coconut source)

            if not _coconut_match_check_3:  #280 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("char" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("column" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                    _coconut_match_set_name_char = _coconut_match_args[0]  #280 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #280 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("column")  #280 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) >= 1):  #280 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_23[0]  #280 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_24  #280 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut.list(_coconut_match_temp_23)[1:]  #280 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_25  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_3 = True  #280 (line in Coconut source)
                if _coconut_match_check_3:  #280 (line in Coconut source)
                    char = _coconut_match_set_name_char  #280 (line in Coconut source)
                    op = _coconut_match_set_name_op  #280 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #280 (line in Coconut source)
                    column = _coconut_match_set_name_column  #280 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #280 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _column_of\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #280 (line in Coconut source)

                    chars, width = _width(op)[0]  #281 (line in Coconut source)
                    if char > chars:  #283 (line in Coconut source)
                        try:  #283 (line in Coconut source)
                            _coconut_tre_check_0 = _column_of is _coconut_recursive_func_0  #283 (line in Coconut source)
                        except _coconut.NameError:  #283 (line in Coconut source)
                            _coconut_tre_check_0 = False  #283 (line in Coconut source)
                        if _coconut_tre_check_0:  #283 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(char - chars, rest, column + width)  #282 (line in Coconut source)
                            continue  #282 (line in Coconut source)
                        else:  #283 (line in Coconut source)
                            return _coconut_tail_call_of(_column_of)(char - chars, rest, column + width)  #283 (line in Coconut source)
                    return column + (width if char == chars else columnsToCharOffset(char, op))  #284 (line in Coconut source)



            if _coconut_match_check_3 is False:  #277 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _column_of', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)
            return None  #277 (line in Coconut source)

    _coconut_recursive_func_0 = _column_of  #277 (line in Coconut source)



@_coconut_tco  #288 (line in Coconut source)
def limitAttrForDisplay(output: Output, attr: Attr) -> Attr:  #288 (line in Coconut source)
    """limitAttrForDisplay :: Output -> Attr -> Attr -- without colors that it can't show"""  #289 (line in Coconut source)
    _coconut_where_mode_0 = output.outputColorMode  #294 (line in Coconut source)


    if _coconut_where_mode_0 == FullColor():  #290 (line in Coconut source)
        return attr  #290 (line in Coconut source)
    return _coconut_tail_call_of(attr._replace)(  #290 (line in Coconut source)
        attrForeColor=_limited(_coconut_where_mode_0, attr.attrForeColor),  #291 (line in Coconut source)
        attrBackColor=_limited(_coconut_where_mode_0, attr.attrBackColor))  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitAttrForDisplay)  #288 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    def _limited(mode: ColorMode, color: MaybeDefault[Color]) -> MaybeDefault[Color]:  #297 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, FullColor, 'FullColor', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, NoColor, 'NoColor', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, ColorMode8, 'ColorMode8', 0)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, ColorMode16, 'ColorMode16', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        if not (isinstance)(color, SetTo):  #299 (line in Coconut source)
            return color  #299 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(FullColor, _coconut.typing.cast(FullColor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #300 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_1):  #300 (line in Coconut source)
            return color  #300 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(NoColor, _coconut.typing.cast(NoColor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #301 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_2):  #301 (line in Coconut source)
            return Default()  #301 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(ColorMode8, _coconut.typing.cast(ColorMode8, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #302 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_3) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #302 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(SetTo)(color)[0]  #302 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ISOColor)  #302 (line in Coconut source)
            _coconut_case_n_0 = _coconut.fields_of(ISOColor)(_coconut_case_item_1)[0]  #302 (line in Coconut source)
            return SetTo(ISOColor(_coconut_case_n_0 % 8))  #302 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(ColorMode16, _coconut.typing.cast(ColorMode16, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #303 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_4) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #303 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(SetTo)(color)[0]  #303 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, ISOColor)  #303 (line in Coconut source)
            _coconut_case_n_1 = _coconut.fields_of(ISOColor)(_coconut_case_item_2)[0]  #303 (line in Coconut source)
            return SetTo(ISOColor(_coconut_case_n_1))  #303 (line in Coconut source)
        if _coconut.isinstance(mode, ColorMode240) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #304 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(SetTo)(color)[0]  #304 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, ISOColor)  #304 (line in Coconut source)
            _coconut_case_n_2 = _coconut.fields_of(ISOColor)(_coconut_case_item_3)[0]  #304 (line in Coconut source)
            return SetTo(ISOColor(_coconut_case_n_2))  #304 (line in Coconut source)
        if _coconut.isinstance(mode, ColorMode240) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #305 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(SetTo)(color)[0]  #305 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Color240)  #305 (line in Coconut source)
            _coconut_case_colors_0 = _coconut.fields_of(ColorMode240)(mode)[0]  #305 (line in Coconut source)
            _coconut_case_n_3 = _coconut.fields_of(Color240)(_coconut_case_item_4)[0]  #305 (line in Coconut source)
            if _coconut_case_n_3 <= _coconut_case_colors_0:  #305 (line in Coconut source)
                return SetTo(Color240(_coconut_case_n_3))  #305 (line in Coconut source)
        if _coconut.isinstance(mode, ColorMode240) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #306 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(SetTo)(color)[0]  #306 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, RGBColor)  #306 (line in Coconut source)
            _coconut_case_colors_1 = _coconut.fields_of(ColorMode240)(mode)[0]  #306 (line in Coconut source)
            r = _coconut.fields_of(RGBColor)(_coconut_case_item_5)[0]  #306 (line in Coconut source)
            g = _coconut.fields_of(RGBColor)(_coconut_case_item_5)[1]  #306 (line in Coconut source)
            b = _coconut.fields_of(RGBColor)(_coconut_case_item_5)[2]  #306 (line in Coconut source)
            return _limited(  #306 (line in Coconut source)
                ColorMode240(_coconut_case_colors_1), SetTo(color240(r, g, b)))  #307 (line in Coconut source)
        return Default()  #309 (line in Coconut source)


else:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    @_coconut_match_params('1 mode, color', {"mode": 'ColorMode', "color": 'MaybeDefault[Color]', "return": 'MaybeDefault[Color]'})  #297 (line in Coconut source)
    def _limited(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #297 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #297 (line in Coconut source)
        while True:  #297 (line in Coconut source)
            _coconut_match_check_4 = False  # type: _coconut.bool  #297 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #297 (line in Coconut source)
            if not _coconut_match_check_4:  #299 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("color" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("color")  #299 (line in Coconut source)
                    _coconut_match_set_name_color = _coconut_match_temp_26  #299 (line in Coconut source)
                    if not _coconut_match_kwargs:  #299 (line in Coconut source)
                        _coconut_match_check_4 = True  #299 (line in Coconut source)
                if _coconut_match_check_4:  #299 (line in Coconut source)
                    color = _coconut_match_set_name_color  #299 (line in Coconut source)
                    if not (isinstance)(color, SetTo):  #299 (line in Coconut source)

                        return color  #299 (line in Coconut source)
                    else:  #299 (line in Coconut source)
                        _coconut_match_check_4 = False  #299 (line in Coconut source)

            if not _coconut_match_check_4:  #300 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("color" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #300 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("color")  #300 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, FullColor):  #300 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, FullColor, 'FullColor', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                        _coconut_match_set_name_color = _coconut_match_temp_28  #300 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #300 (line in Coconut source)
                            if not _coconut_match_kwargs:  #300 (line in Coconut source)
                                _coconut_match_check_4 = True  #300 (line in Coconut source)
                if _coconut_match_check_4:  #300 (line in Coconut source)
                    color = _coconut_match_set_name_color  #300 (line in Coconut source)

                    return color  #300 (line in Coconut source)

            if not _coconut_match_check_4:  #301 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
                if _coconut_match_args_len == 2:  #301 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #301 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, NoColor):  #301 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NoColor, 'NoColor', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #301 (line in Coconut source)
                            if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                _coconut_match_check_4 = True  #301 (line in Coconut source)
                if _coconut_match_check_4:  #301 (line in Coconut source)

                    return _coconut_tail_call_of(Default)()  #301 (line in Coconut source)

            if not _coconut_match_check_4:  #302 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
                if _coconut_match_args_len == 2:  #302 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #302 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #302 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_32, ColorMode8)) and (_coconut.isinstance(_coconut_match_temp_33, SetTo)):  #302 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, ColorMode8, 'ColorMode8', 0)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                        if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #302 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_35[0]  #302 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_36, ISOColor):  #302 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                                if _coconut_match_temp_37 is not None:  #302 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_37[0]  #302 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                        _coconut_match_check_4 = True  #302 (line in Coconut source)
                if _coconut_match_check_4:  #302 (line in Coconut source)
                    n = _coconut_match_set_name_n  #302 (line in Coconut source)

                    return _coconut_tail_call_of(SetTo)(ISOColor(n % 8))  #302 (line in Coconut source)

            if not _coconut_match_check_4:  #303 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
                if _coconut_match_args_len == 2:  #303 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #303 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #303 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_38, ColorMode16)) and (_coconut.isinstance(_coconut_match_temp_39, SetTo)):  #303 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, ColorMode16, 'ColorMode16', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                        if (_coconut_match_temp_40 is not None) and (_coconut_match_temp_41 is not None):  #303 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41[0]  #303 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_42, ISOColor):  #303 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                                if _coconut_match_temp_43 is not None:  #303 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_43[0]  #303 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                                        _coconut_match_check_4 = True  #303 (line in Coconut source)
                if _coconut_match_check_4:  #303 (line in Coconut source)
                    n = _coconut_match_set_name_n  #303 (line in Coconut source)

                    return _coconut_tail_call_of(SetTo)(ISOColor(n))  #303 (line in Coconut source)

            if not _coconut_match_check_4:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
                if _coconut_match_args_len == 2:  #304 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #304 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1]  #304 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_44, ColorMode240)) and (_coconut.isinstance(_coconut_match_temp_45, SetTo)):  #304 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                        if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_47 is not None):  #304 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47[0]  #304 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_48, ISOColor):  #304 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                                if _coconut_match_temp_49 is not None:  #304 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_49[0]  #304 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #304 (line in Coconut source)
                                        _coconut_match_check_4 = True  #304 (line in Coconut source)
                if _coconut_match_check_4:  #304 (line in Coconut source)
                    n = _coconut_match_set_name_n  #304 (line in Coconut source)

                    return _coconut_tail_call_of(SetTo)(ISOColor(n))  #304 (line in Coconut source)

            if not _coconut_match_check_4:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
                if _coconut_match_args_len == 2:  #305 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #305 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #305 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_50, ColorMode240)) and (_coconut.isinstance(_coconut_match_temp_51, SetTo)):  #305 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                        if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #305 (line in Coconut source)
                            _coconut_match_set_name_colors = _coconut_match_temp_52[0]  #305 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_53[0]  #305 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, Color240):  #305 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                                if _coconut_match_temp_55 is not None:  #305 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_55[0]  #305 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #305 (line in Coconut source)
                                        _coconut_match_check_4 = True  #305 (line in Coconut source)
                if _coconut_match_check_4:  #305 (line in Coconut source)
                    colors = _coconut_match_set_name_colors  #305 (line in Coconut source)
                    n = _coconut_match_set_name_n  #305 (line in Coconut source)
                    if n <= colors:  #305 (line in Coconut source)

                        return _coconut_tail_call_of(SetTo)(Color240(n))  #305 (line in Coconut source)
                    else:  #305 (line in Coconut source)
                        _coconut_match_check_4 = False  #305 (line in Coconut source)

            if not _coconut_match_check_4:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 2:  #306 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #306 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1]  #306 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_56, ColorMode240)) and (_coconut.isinstance(_coconut_match_temp_57, SetTo)):  #306 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                        if (_coconut_match_temp_58 is not None) and (_coconut_match_temp_59 is not None):  #306 (line in Coconut source)
                            _coconut_match_set_name_colors = _coconut_match_temp_58[0]  #306 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut_match_temp_59[0]  #306 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_60, RGBColor):  #306 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                                if _coconut_match_temp_61 is not None:  #306 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_61[0]  #306 (line in Coconut source)
                                    _coconut_match_set_name_g = _coconut_match_temp_61[1]  #306 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_61[2]  #306 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                        _coconut_match_check_4 = True  #306 (line in Coconut source)
                if _coconut_match_check_4:  #306 (line in Coconut source)
                    colors = _coconut_match_set_name_colors  #306 (line in Coconut source)
                    r = _coconut_match_set_name_r  #306 (line in Coconut source)
                    g = _coconut_match_set_name_g  #306 (line in Coconut source)
                    b = _coconut_match_set_name_b  #306 (line in Coconut source)

                    try:  #306 (line in Coconut source)
                        _coconut_tre_check_0 = _limited is _coconut_recursive_func_1  #306 (line in Coconut source)
                    except _coconut.NameError:  #306 (line in Coconut source)
                        _coconut_tre_check_0 = False  #306 (line in Coconut source)
                    if _coconut_tre_check_0:  #306 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(  #306 (line in Coconut source)
                            ColorMode240(colors), SetTo(color240(r, g, b)))  #307 (line in Coconut source)
                        continue  #306 (line in Coconut source)
                    else:  #306 (line in Coconut source)
                        return _coconut_tail_call_of(_limited)(  #306 (line in Coconut source)
                            ColorMode240(colors), SetTo(color240(r, g, b)))  #307 (line in Coconut source)


            if not _coconut_match_check_4:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 2:  #309 (line in Coconut source)
                    if not _coconut_match_kwargs:  #309 (line in Coconut source)
                        _coconut_match_check_4 = True  #309 (line in Coconut source)
                if _coconut_match_check_4:  #309 (line in Coconut source)

                    return _coconut_tail_call_of(Default)()  #309 (line in Coconut source)



            if _coconut_match_check_4 is False:  #297 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _limited', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)
            return None  #297 (line in Coconut source)

    _coconut_recursive_func_1 = _limited  #297 (line in Coconut source)



__all__ = [  #312 (line in Coconut source)
    "Mode",  #313 (line in Coconut source)
    "AssumedState",  #314 (line in Coconut source)
    "initialAssumedState",  #315 (line in Coconut source)
    "Output",  #316 (line in Coconut source)
    "DisplayContext",  #317 (line in Coconut source)
    "displayContext",  #318 (line in Coconut source)
    "setCursorPos",  #319 (line in Coconut source)
    "hideCursor",  #320 (line in Coconut source)
    "showCursor",  #321 (line in Coconut source)
    "outputPicture",  #322 (line in Coconut source)
    "limitAttrForDisplay",  #323 (line in Coconut source)
    "Mouse",  #324 (line in Coconut source)
    "BracketedPaste",  #325 (line in Coconut source)
    "Focus",  #326 (line in Coconut source)
    "Hyperlink"]  #327 (line in Coconut source)
