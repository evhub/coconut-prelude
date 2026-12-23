#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e92858

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from prelude.Graphics.Vty.Attributes.Color import Color  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color240  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode16  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode240  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode8  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import FullColor  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ISOColor  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import NoColor  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import RGBColor  #14 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import color240  #14 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import DisplayAttrDiff  #17 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import displayAttrDiffs  #17 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import fixDisplayAttr  #17 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #18 (line in Coconut source)
from prelude.Graphics.Vty.Picture import AbsoluteCursor  #19 (line in Coconut source)
from prelude.Graphics.Vty.Picture import Cursor  #19 (line in Coconut source)
from prelude.Graphics.Vty.Picture import CursorAt  #19 (line in Coconut source)
from prelude.Graphics.Vty.Picture import NoCursor  #19 (line in Coconut source)
from prelude.Graphics.Vty.Picture import Picture  #19 (line in Coconut source)
from prelude.Graphics.Vty.Picture import PositionOnly  #19 (line in Coconut source)
from prelude.Graphics.Vty.PictureToSpans import displayOpsForPic  #20 (line in Coconut source)
from prelude.Graphics.Vty.Span import DisplayOps  #21 (line in Coconut source)
from prelude.Graphics.Vty.Span import RowEnd  #21 (line in Coconut source)
from prelude.Graphics.Vty.Span import Skip  #21 (line in Coconut source)
from prelude.Graphics.Vty.Span import SpanOp  #21 (line in Coconut source)
from prelude.Graphics.Vty.Span import SpanOps  #21 (line in Coconut source)
from prelude.Graphics.Vty.Span import TextSpan  #21 (line in Coconut source)
from prelude.Graphics.Vty.Span import columnsToCharOffset  #21 (line in Coconut source)
from prelude.Graphics.Vty.Span import spanOpHasWidth  #21 (line in Coconut source)


class _coconut_union_Mode(_coconut.union_base):  #33 (line in Coconut source)
    """
    data Mode = Mouse | BracketedPaste | Focus | Hyperlink
    -- what can be turned on: events for the mouse, for text that's pasted,
    --  and for the terminal's window becoming the active one, and links
    """  #38 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Mouse], _coconut.typing.Type[BracketedPaste], _coconut.typing.Type[Focus], _coconut.typing.Type[Hyperlink]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mode]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('Mouse', 'BracketedPaste', 'Focus', 'Hyperlink')  #33 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Mode'))(_coconut_union_Mode)  #33 (line in Coconut source)
class Mouse(_coconut_union_Mode, _coconut.collections.namedtuple("Mouse", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class BracketedPaste(_coconut_union_Mode, _coconut.collections.namedtuple("BracketedPaste", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Focus(_coconut_union_Mode, _coconut.collections.namedtuple("Focus", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class Hyperlink(_coconut_union_Mode, _coconut.collections.namedtuple("Hyperlink", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)



if TYPE_CHECKING:  #33 (line in Coconut source)
    Mode = Mouse | BracketedPaste | Focus | Hyperlink  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_Mode.__union_variants__ = (Mouse, BracketedPaste, Focus, Hyperlink)  #33 (line in Coconut source)
    _coconut_union_Mode.__union__ = _coconut_union_Mode  #33 (line in Coconut source)
    Mode = _coconut_union_Mode  #33 (line in Coconut source)

class AssumedState(_coconut.typing.NamedTuple("AssumedState", [("prevFattr", 'Maybe[FixedAttr]'), ("prevOutputOps", 'Maybe[DisplayOps]')])):  #45 (line in Coconut source)
    """
    data AssumedState = AssumedState {prevFattr :: Maybe FixedAttr, prevOutputOps :: Maybe DisplayOps}
    -- what's on the screen now
    """  #49 (line in Coconut source)


#: initialAssumedState :: AssumedState
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('prevFattr', 'prevOutputOps')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        prevFattr: Maybe[FixedAttr]  #45 (line in Coconut source)
        prevOutputOps: Maybe[DisplayOps]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prevFattr, prevOutputOps,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prevFattr', 'prevOutputOps'))  #45 (line in Coconut source)

initialAssumedState = AssumedState(nothing, nothing)  #53 (line in Coconut source)


class Output(_coconut.typing.NamedTuple("Output", [("terminalID", 'str'), ("releaseTerminal", 'IO[Unit]'), ("reserveDisplay", 'IO[Unit]'), ("releaseDisplay", 'IO[Unit]'), ("setDisplayBounds", '_coconut.typing.Callable[[DisplayRegion], IO[Unit]]'), ("displayBounds", 'IO[DisplayRegion]'), ("outputByteBuffer", '_coconut.typing.Callable[[bytes], IO[Unit]]'), ("supportsCursorVisibility", 'bool'), ("supportsMode", '_coconut.typing.Callable[[Mode], bool]'), ("setMode", '_coconut.typing.Callable[[Mode, bool], IO[Unit]]'), ("getModeStatus", '_coconut.typing.Callable[[Mode], IO[bool]]'), ("assumedStateRef", 'IORef[AssumedState]'), ("mkDisplayContext", '_coconut.typing.Callable[[T.Any, DisplayRegion], IO[T.Any]]'), ("ringTerminalBell", 'IO[Unit]'), ("supportsBell", 'IO[bool]'), ("supportsItalics", 'IO[bool]'), ("supportsStrikethrough", 'IO[bool]'), ("outputColorMode", 'ColorMode'), ("setOutputWindowTitle", '_coconut.typing.Callable[[str], IO[Unit]]')])):  #56 (line in Coconut source)
    """
    data Output = Output {terminalID :: String, releaseTerminal, reserveDisplay, releaseDisplay :: IO (),
        setDisplayBounds :: (Int, Int) -> IO (), displayBounds :: IO DisplayRegion,
        outputByteBuffer :: ByteString -> IO (), supportsCursorVisibility :: Bool, supportsMode :: Mode -> Bool,
        setMode :: Mode -> Bool -> IO (), getModeStatus :: Mode -> IO Bool, …}
    """  #82 (line in Coconut source)

    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('terminalID', 'releaseTerminal', 'reserveDisplay', 'releaseDisplay', 'setDisplayBounds', 'displayBounds', 'outputByteBuffer', 'supportsCursorVisibility', 'supportsMode', 'setMode', 'getModeStatus', 'assumedStateRef', 'mkDisplayContext', 'ringTerminalBell', 'supportsBell', 'supportsItalics', 'supportsStrikethrough', 'outputColorMode', 'setOutputWindowTitle')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        terminalID: str  #56 (line in Coconut source)
        releaseTerminal: IO[Unit]  #56 (line in Coconut source)
        reserveDisplay: IO[Unit]  #56 (line in Coconut source)
        releaseDisplay: IO[Unit]  #56 (line in Coconut source)
        setDisplayBounds: _coconut.typing.Callable[[DisplayRegion], IO[Unit]]  #56 (line in Coconut source)
        displayBounds: IO[DisplayRegion]  #56 (line in Coconut source)
        outputByteBuffer: _coconut.typing.Callable[[bytes], IO[Unit]]  #56 (line in Coconut source)
        supportsCursorVisibility: bool  #56 (line in Coconut source)
        supportsMode: _coconut.typing.Callable[[Mode], bool]  #56 (line in Coconut source)
        setMode: _coconut.typing.Callable[[Mode, bool], IO[Unit]]  #56 (line in Coconut source)
        getModeStatus: _coconut.typing.Callable[[Mode], IO[bool]]  #56 (line in Coconut source)
        assumedStateRef: IORef[AssumedState]  #56 (line in Coconut source)
        mkDisplayContext: _coconut.typing.Callable[[T.Any, DisplayRegion], IO[T.Any]]  #56 (line in Coconut source)
        ringTerminalBell: IO[Unit]  #56 (line in Coconut source)
        supportsBell: IO[bool]  #56 (line in Coconut source)
        supportsItalics: IO[bool]  #56 (line in Coconut source)
        supportsStrikethrough: IO[bool]  #56 (line in Coconut source)
        outputColorMode: ColorMode  #56 (line in Coconut source)
        setOutputWindowTitle: _coconut.typing.Callable[[str], IO[Unit]]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (terminalID, releaseTerminal, reserveDisplay, releaseDisplay, setDisplayBounds, displayBounds, outputByteBuffer, supportsCursorVisibility, supportsMode, setMode, getModeStatus, assumedStateRef, mkDisplayContext, ringTerminalBell, supportsBell, supportsItalics, supportsStrikethrough, outputColorMode, setOutputWindowTitle,) = _coconut.data_field_getters(19)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    def __repr__(self) -> str:  #84 (line in Coconut source)
        return f"<Output {self.terminalID}>"  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('terminalID', 'releaseTerminal', 'reserveDisplay', 'releaseDisplay', 'setDisplayBounds', 'displayBounds', 'outputByteBuffer', 'supportsCursorVisibility', 'supportsMode', 'setMode', 'getModeStatus', 'assumedStateRef', 'mkDisplayContext', 'ringTerminalBell', 'supportsBell', 'supportsItalics', 'supportsStrikethrough', 'outputColorMode', 'setOutputWindowTitle'))  #84 (line in Coconut source)

class DisplayContext(_coconut.typing.NamedTuple("DisplayContext", [("contextDevice", 'Output'), ("contextRegion", 'DisplayRegion'), ("writeMoveCursor", '_coconut.typing.Callable[[int, int], bytes]'), ("writeShowCursor", 'bytes'), ("writeHideCursor", 'bytes'), ("writeSetAttr", '_coconut.typing.Callable[[bool, FixedAttr, Attr, DisplayAttrDiff], bytes]'), ("writeDefaultAttr", '_coconut.typing.Callable[[bool], bytes]'), ("writeRowEnd", 'bytes'), ("inlineHack", 'IO[Unit]')])):  #87 (line in Coconut source)
    """
    data DisplayContext = DisplayContext {contextDevice :: Output, contextRegion :: DisplayRegion,
        writeMoveCursor :: Int -> Int -> Write, writeShowCursor, writeHideCursor :: Write,
        writeSetAttr :: Bool -> FixedAttr -> Attr -> DisplayAttrDiff -> Write, writeDefaultAttr :: Bool -> Write,
        writeRowEnd :: Write, inlineHack :: IO ()}
    -- what to write to a terminal of a size; a Write is bytes
    """  #104 (line in Coconut source)

    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('contextDevice', 'contextRegion', 'writeMoveCursor', 'writeShowCursor', 'writeHideCursor', 'writeSetAttr', 'writeDefaultAttr', 'writeRowEnd', 'inlineHack')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        contextDevice: Output  #87 (line in Coconut source)
        contextRegion: DisplayRegion  #87 (line in Coconut source)
        writeMoveCursor: _coconut.typing.Callable[[int, int], bytes]  #87 (line in Coconut source)
        writeShowCursor: bytes  #87 (line in Coconut source)
        writeHideCursor: bytes  #87 (line in Coconut source)
        writeSetAttr: _coconut.typing.Callable[[bool, FixedAttr, Attr, DisplayAttrDiff], bytes]  #87 (line in Coconut source)
        writeDefaultAttr: _coconut.typing.Callable[[bool], bytes]  #87 (line in Coconut source)
        writeRowEnd: bytes  #87 (line in Coconut source)
        inlineHack: IO[Unit]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contextDevice, contextRegion, writeMoveCursor, writeShowCursor, writeHideCursor, writeSetAttr, writeDefaultAttr, writeRowEnd, inlineHack,) = _coconut.data_field_getters(9)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

    def __repr__(self) -> str:  #106 (line in Coconut source)
        return f"<DisplayContext {self.contextRegion}>"  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contextDevice', 'contextRegion', 'writeMoveCursor', 'writeShowCursor', 'writeHideCursor', 'writeSetAttr', 'writeDefaultAttr', 'writeRowEnd', 'inlineHack'))  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def displayContext(output: Output, region: DisplayRegion) -> IO[DisplayContext]:  #109 (line in Coconut source)
    """displayContext :: Output -> DisplayRegion -> IO DisplayContext"""  #110 (line in Coconut source)
    return _coconut_tail_call_of(output.mkDisplayContext)(output, region)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayContext)  #109 (line in Coconut source)


@do  #114 (line in Coconut source)
async def _write(output: Output, what: _coconut.typing.Callable[[DisplayContext], bytes]) -> IO[Unit]:  #115 (line in Coconut source)
    context = await displayContext(output, await output.displayBounds)  #116 (line in Coconut source)
    return output.outputByteBuffer(what(context))  #117 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #114 (line in Coconut source)


@do  #120 (line in Coconut source)
async def setCursorPos(output: Output, x: int, y: int) -> IO[Unit]:  #121 (line in Coconut source)
    """setCursorPos :: Output -> Int -> Int -> IO () -- if it's on the screen"""  #122 (line in Coconut source)
    w, h = await output.displayBounds  #123 (line in Coconut source)
    return _write(output, lambda c: c.writeMoveCursor(x, y)) if 0 <= x < w and 0 <= y < h else pure(())  #124 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCursorPos)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def hideCursor(output: Output) -> IO[Unit]:  #127 (line in Coconut source)
    """hideCursor :: Output -> IO ()"""  #128 (line in Coconut source)
    return _coconut_tail_call_of(_write)(output, ((lambda _coconut_obj: _coconut_obj.writeHideCursor) if TYPE_CHECKING else _coconut.operator.attrgetter("writeHideCursor")))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hideCursor)  #127 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def showCursor(output: Output) -> IO[Unit]:  #132 (line in Coconut source)
    """showCursor :: Output -> IO ()"""  #133 (line in Coconut source)
    return _coconut_tail_call_of(_write)(output, ((lambda _coconut_obj: _coconut_obj.writeShowCursor) if TYPE_CHECKING else _coconut.operator.attrgetter("writeShowCursor")))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCursor)  #132 (line in Coconut source)


@do  #137 (line in Coconut source)
async def outputPicture(context: DisplayContext, pic: Picture) -> IO[Unit]:  #138 (line in Coconut source)
    """outputPicture :: DisplayContext -> Picture -> IO () -- writes what isn't on the screen yet"""  #139 (line in Coconut source)
    output = context.contextDevice  #140 (line in Coconut source)
    links = await output.getModeStatus(Hyperlink())  #141 (line in Coconut source)
    state = await readIORef(output.assumedStateRef)  #142 (line in Coconut source)
    ops = displayOpsForPic(pic, context.contextRegion)  #143 (line in Coconut source)
    _coconut_match_result_0: DisplayOps  #144 (line in Coconut source)
    _coconut_case_match_to_0 = state.prevOutputOps  #144 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_match_set_name_shown = _coconut_sentinel  #145 (line in Coconut source)
        shown = _coconut_sentinel  #145 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #145 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #145 (line in Coconut source)
            _coconut_match_set_name_shown = _coconut_match_temp_0[0]  #145 (line in Coconut source)
            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
    if _coconut_case_match_check_0:  #145 (line in Coconut source)
        shown = _coconut_match_set_name_shown  #145 (line in Coconut source)
    if _coconut_case_match_check_0 and not (len(shown) == len(ops) and _across(shown) == _across(ops)):  #145 (line in Coconut source)
        _coconut_case_match_check_0 = False  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            assert len(shown) == len(ops) and _across(shown) == _across(ops)  #145 (line in Coconut source)
        _coconut_match_result_0 = shown  #145 (line in Coconut source)
    else:  #146 (line in Coconut source)
        _coconut_match_result_0 = ()  #146 (line in Coconut source)
    before: DisplayOps = _coconut_match_result_0  #144 (line in Coconut source)

    rows = [  #147 (line in Coconut source)
        _row(links, context, y, row) for y, row in enumerate(ops)  #148 (line in Coconut source)
        if not before or before[y] != row]  #149 (line in Coconut source)
    await output.outputByteBuffer(b"".join([  #151 (line in Coconut source)
        context.writeHideCursor if output.supportsCursorVisibility else b"",  #152 (line in Coconut source)
        *rows,  #153 (line in Coconut source)
        _cursor(context, ops, pic.picCursor) if output.supportsCursorVisibility else b""]))  #154 (line in Coconut source)
    return modifyIORef(output.assumedStateRef, _coconut.operator.methodcaller("_replace", prevOutputOps=Just(ops)))  #156 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputPicture)  #137 (line in Coconut source)


def _across(ops: DisplayOps) -> int:  #159 (line in Coconut source)
    """The width of the screen that these are for."""  #160 (line in Coconut source)
    return sum((n for _, n in _widths(ops[0]))) if ops else 0  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_across)  #159 (line in Coconut source)


def _widths(row: SpanOps) -> T.List[(_coconut.typing.Tuple[int, int])]:  #164 (line in Coconut source)
    return [width for op in row for width in _width(op)]  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_widths)  #164 (line in Coconut source)


def _width(op: SpanOp) -> T.List[(_coconut.typing.Tuple[int, int])]:  #169 (line in Coconut source)
    _coconut_case_match_to_1 = spanOpHasWidth(op)  #170 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #171 (line in Coconut source)
        _coconut_match_set_name_width = _coconut_sentinel  #171 (line in Coconut source)
        width = _coconut_sentinel  #171 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #171 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #171 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_match_temp_1[0]  #171 (line in Coconut source)
            _coconut_case_match_check_1 = True  #171 (line in Coconut source)
    if _coconut_case_match_check_1:  #171 (line in Coconut source)
        width = _coconut_match_set_name_width  #171 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #171 (line in Coconut source)
        return [width,]  #172 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #173 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #173 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #173 (line in Coconut source)
                _coconut_case_match_check_1 = True  #173 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #173 (line in Coconut source)
            return []  #174 (line in Coconut source)


#: How text looks at the start of a line.
    if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #170 (line in Coconut source)
                _coconut.match_already_handled()  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #170 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #169 (line in Coconut source)


_plain = FixedAttr(defaultStyleMask, nothing, nothing, nothing)  #178 (line in Coconut source)


def _row(links: bool, context: DisplayContext, y: int, row: SpanOps) -> bytes:  #181 (line in Coconut source)
    """Everything to write for one line."""  #182 (line in Coconut source)
    looks = reduce(lambda before, op: [*before, _after(context, before[-1], op)], row, [_plain,])  #183 (line in Coconut source)
    return b"".join([  #184 (line in Coconut source)
        context.writeMoveCursor(0, y),  #185 (line in Coconut source)
        context.writeDefaultAttr(links),  #186 (line in Coconut source)
        *(_span(links, context, before, op) for before, op in zip(looks, row))])  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #181 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def _after(context: DisplayContext, before: FixedAttr, op: SpanOp) -> FixedAttr:  #191 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut.isinstance(op, TextSpan):  #193 (line in Coconut source)
            attr = _coconut.fields_of(TextSpan)(op)[0]  #193 (line in Coconut source)
            return fixDisplayAttr(  #193 (line in Coconut source)
                before, limitAttrForDisplay(context.contextDevice, attr))  #194 (line in Coconut source)
        return before  #196 (line in Coconut source)


else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('3 context, before, op', {"context": 'DisplayContext', "before": 'FixedAttr', "op": 'SpanOp', "return": 'FixedAttr'})  #192 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        if not _coconut_match_check_0:  #193 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #193 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #193 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, TextSpan):  #193 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_4[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_0 = True  #193 (line in Coconut source)
            if _coconut_match_check_0:  #193 (line in Coconut source)
                context = _coconut_match_set_name_context  #193 (line in Coconut source)
                before = _coconut_match_set_name_before  #193 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #193 (line in Coconut source)

                return _coconut_tail_call_of(fixDisplayAttr)(  #193 (line in Coconut source)
                    before, limitAttrForDisplay(context.contextDevice, attr))  #194 (line in Coconut source)

        if not _coconut_match_check_0:  #196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_0 = True  #196 (line in Coconut source)
            if _coconut_match_check_0:  #196 (line in Coconut source)
                before = _coconut_match_set_name_before  #196 (line in Coconut source)

                return before  #196 (line in Coconut source)



        if _coconut_match_check_0 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after:', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




if TYPE_CHECKING:  #199 (line in Coconut source)
    def _span(links: bool, context: DisplayContext, before: FixedAttr, op: SpanOp) -> bytes:  #199 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RowEnd, 'RowEnd', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut.isinstance(op, TextSpan):  #201 (line in Coconut source)
            attr = _coconut.fields_of(TextSpan)(op)[0]  #201 (line in Coconut source)
            text = _coconut.fields_of(TextSpan)(op)[3]  #201 (line in Coconut source)
            limited = limitAttrForDisplay(context.contextDevice, attr)  #202 (line in Coconut source)
            changes = displayAttrDiffs(before, fixDisplayAttr(before, limited))  #203 (line in Coconut source)
            return context.writeSetAttr(links, before, limited, changes) + text.encode("utf-8", "replace")  #204 (line in Coconut source)
        if _coconut.isinstance(op, RowEnd):  #205 (line in Coconut source)
            return context.writeDefaultAttr(links) + context.writeRowEnd  #205 (line in Coconut source)
        if _coconut.isinstance(op, Skip):  #206 (line in Coconut source)
            return b""  #206 (line in Coconut source)


        raise _coconut.NotImplementedError  #199 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(links: bool, context: DisplayContext, before: FixedAttr, op: SpanOp) -> None:  #199 (line in Coconut source)
        if _coconut.isinstance(op, _coconut.unhandled_data_type(TextSpan, 4)[0] or TextSpan) or _coconut.isinstance(op, _coconut.unhandled_data_type(RowEnd, 1)[0] or RowEnd) or _coconut.isinstance(op, _coconut.unhandled_data_type(Skip, 1)[0] or Skip):  #199 (line in Coconut source)
            pass  #199 (line in Coconut source)
        else:  #199 (line in Coconut source)
            _coconut.match_must_be_total(op)  #199 (line in Coconut source)

else:  #199 (line in Coconut source)
    @_coconut_match_params('4 links, context, before, op', {"links": 'bool', "context": 'DisplayContext', "before": 'FixedAttr', "op": 'SpanOp', "return": 'bytes'})  #199 (line in Coconut source)
    def _span(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        if not _coconut_match_check_1:  #201 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("links" not in _coconut_match_kwargs) and ("context" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                _coconut_match_set_name_links = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[1]  #201 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[2]  #201 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, TextSpan):  #201 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_6[0]  #201 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_6[3]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_1 = True  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)
                links = _coconut_match_set_name_links  #201 (line in Coconut source)
                context = _coconut_match_set_name_context  #201 (line in Coconut source)
                before = _coconut_match_set_name_before  #201 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #201 (line in Coconut source)
                text = _coconut_match_set_name_text  #201 (line in Coconut source)

                limited = limitAttrForDisplay(context.contextDevice, attr)  #202 (line in Coconut source)
                changes = displayAttrDiffs(before, fixDisplayAttr(before, limited))  #203 (line in Coconut source)
                return context.writeSetAttr(links, before, limited, changes) + text.encode("utf-8", "replace")  #204 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("links" not in _coconut_match_kwargs) and ("context" not in _coconut_match_kwargs):  #205 (line in Coconut source)
                _coconut_match_set_name_links = _coconut_match_args[0]  #205 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[1]  #205 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, RowEnd):  #205 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, RowEnd, 'RowEnd', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                links = _coconut_match_set_name_links  #205 (line in Coconut source)
                context = _coconut_match_set_name_context  #205 (line in Coconut source)

                return context.writeDefaultAttr(links) + context.writeRowEnd  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #206 (line in Coconut source)
            if _coconut_match_args_len == 4:  #206 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Skip):  #206 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)

                return b""  #206 (line in Coconut source)



        if _coconut_match_check_1 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _span:', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _cursor(context: DisplayContext, ops: DisplayOps, cursor: Cursor) -> bytes:  #209 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, NoCursor, 'NoCursor', 0)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, AbsoluteCursor, 'AbsoluteCursor', 2)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, PositionOnly, 'PositionOnly', 3)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, PositionOnly, 'PositionOnly', 3)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, CursorAt, 'CursorAt', 2)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NoCursor, _coconut.typing.cast(NoCursor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #211 (line in Coconut source)
        if _coconut.is_instance(cursor, _coconut_case_instance_0):  #211 (line in Coconut source)
            return b""  #211 (line in Coconut source)
        if _coconut.isinstance(cursor, AbsoluteCursor):  #212 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(AbsoluteCursor)(cursor)[0]  #212 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(AbsoluteCursor)(cursor)[1]  #212 (line in Coconut source)
            return context.writeShowCursor + _move(context, _coconut_case_x_0, _coconut_case_y_0)  #212 (line in Coconut source)
        if _coconut.isinstance(cursor, PositionOnly) and _coconut.bool():  #213 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(PositionOnly)(cursor)[0]  #213 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.bool) and _coconut_case_item_0 is True  #213 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(PositionOnly)(cursor)[1]  #213 (line in Coconut source)
            _coconut_case_y_1 = _coconut.fields_of(PositionOnly)(cursor)[2]  #213 (line in Coconut source)
            return _move(context, _coconut_case_x_1, _coconut_case_y_1)  #213 (line in Coconut source)
        if _coconut.isinstance(cursor, PositionOnly):  #214 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(PositionOnly)(cursor)[1]  #214 (line in Coconut source)
            _coconut_case_y_2 = _coconut.fields_of(PositionOnly)(cursor)[2]  #214 (line in Coconut source)
            return _move(context, _column(context, ops, _coconut_case_x_2, _coconut_case_y_2), _coconut_case_y_2)  #214 (line in Coconut source)
        if _coconut.isinstance(cursor, CursorAt):  #215 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #215 (line in Coconut source)
            _coconut_case_y_3 = _coconut.fields_of(CursorAt)(cursor)[1]  #215 (line in Coconut source)
            return context.writeShowCursor + _move(context, _column(context, ops, _coconut_case_x_3, _coconut_case_y_3), _coconut_case_y_3)  #215 (line in Coconut source)


        raise _coconut.NotImplementedError  #209 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(context: DisplayContext, ops: DisplayOps, cursor: Cursor) -> None:  #209 (line in Coconut source)
        if _coconut.isinstance(cursor, _coconut.unhandled_data_type(NoCursor, 0)[0] or NoCursor) or _coconut.isinstance(cursor, _coconut.unhandled_data_type(AbsoluteCursor, 2)[0] or AbsoluteCursor) or _coconut.isinstance(cursor, _coconut.unhandled_data_type(PositionOnly, 3)[0] or PositionOnly) or _coconut.isinstance(cursor, _coconut.unhandled_data_type(CursorAt, 2)[0] or CursorAt):  #209 (line in Coconut source)
            pass  #209 (line in Coconut source)
        else:  #209 (line in Coconut source)
            _coconut.match_must_be_total(cursor)  #209 (line in Coconut source)

else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('3 context, ops, cursor', {"context": 'DisplayContext', "ops": 'DisplayOps', "cursor": 'Cursor', "return": 'bytes'})  #210 (line in Coconut source)
    def _cursor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_2:  #211 (line in Coconut source)
            if _coconut_match_args_len == 3:  #211 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, NoCursor):  #211 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, NoCursor, 'NoCursor', 0)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_2 = True  #211 (line in Coconut source)
            if _coconut_match_check_2:  #211 (line in Coconut source)

                return b""  #211 (line in Coconut source)

        if not _coconut_match_check_2:  #212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, AbsoluteCursor):  #212 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, AbsoluteCursor, 'AbsoluteCursor', 2)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #212 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_14[1]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_2 = True  #212 (line in Coconut source)
            if _coconut_match_check_2:  #212 (line in Coconut source)
                context = _coconut_match_set_name_context  #212 (line in Coconut source)
                x = _coconut_match_set_name_x  #212 (line in Coconut source)
                y = _coconut_match_set_name_y  #212 (line in Coconut source)

                return context.writeShowCursor + _move(context, x, y)  #212 (line in Coconut source)

        if not _coconut_match_check_2:  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, PositionOnly):  #213 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, PositionOnly, 'PositionOnly', 3)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] is True):  #213 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[1]  #213 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_16[2]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_2 = True  #213 (line in Coconut source)
            if _coconut_match_check_2:  #213 (line in Coconut source)
                context = _coconut_match_set_name_context  #213 (line in Coconut source)
                x = _coconut_match_set_name_x  #213 (line in Coconut source)
                y = _coconut_match_set_name_y  #213 (line in Coconut source)

                return _coconut_tail_call_of(_move)(context, x, y)  #213 (line in Coconut source)

        if not _coconut_match_check_2:  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs) and ("ops" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_set_name_ops = _coconut_match_args[1]  #214 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, PositionOnly):  #214 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, PositionOnly, 'PositionOnly', 3)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[1]  #214 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_18[2]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_2 = True  #214 (line in Coconut source)
            if _coconut_match_check_2:  #214 (line in Coconut source)
                context = _coconut_match_set_name_context  #214 (line in Coconut source)
                ops = _coconut_match_set_name_ops  #214 (line in Coconut source)
                x = _coconut_match_set_name_x  #214 (line in Coconut source)
                y = _coconut_match_set_name_y  #214 (line in Coconut source)

                return _coconut_tail_call_of(_move)(context, _column(context, ops, x, y), y)  #214 (line in Coconut source)

        if not _coconut_match_check_2:  #215 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("context" not in _coconut_match_kwargs) and ("ops" not in _coconut_match_kwargs):  #215 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_set_name_ops = _coconut_match_args[1]  #215 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, CursorAt):  #215 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, CursorAt, 'CursorAt', 2)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #215 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_20[1]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_2 = True  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                context = _coconut_match_set_name_context  #215 (line in Coconut source)
                ops = _coconut_match_set_name_ops  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)
                y = _coconut_match_set_name_y  #215 (line in Coconut source)

                return context.writeShowCursor + _move(context, _column(context, ops, x, y), y)  #215 (line in Coconut source)



        if _coconut_match_check_2 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cursor:', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)




def _clamp(last: int, n: int) -> int:  #218 (line in Coconut source)
    return max(0, min(last, n))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clamp)  #218 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _move(context: DisplayContext, x: int, y: int) -> bytes:  #221 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_h_0 = context.contextRegion  #222 (line in Coconut source)


    return _coconut_tail_call_of(context.writeMoveCursor)(_clamp(_coconut_where_w_0 - 1, x), _clamp(_coconut_where_h_0 - 1, y))  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #221 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _column(context: DisplayContext, ops: DisplayOps, x: int, y: int) -> int:  #225 (line in Coconut source)
    """The column of a character of a line."""  #226 (line in Coconut source)
    _coconut_where_w_1, _coconut_where_h_1 = context.contextRegion  #228 (line in Coconut source)


    return _coconut_tail_call_of(_column_of)(_clamp(_coconut_where_w_1 - 1, x), list(ops[_clamp(_coconut_where_h_1 - 1, y)]) if ops else [], 0)  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #225 (line in Coconut source)


if TYPE_CHECKING:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    def _column_of(char: int, row: _coconut.typing.Sequence[SpanOp], column: int) -> int:  #231 (line in Coconut source)

        if _coconut.isinstance(row, _coconut.abc.Sequence) and not _coconut.isinstance(row, (_coconut.str, _coconut.bytes)) and _coconut.len(row) == 0:  #233 (line in Coconut source)
            return column  #233 (line in Coconut source)
        if _coconut.isinstance(row, _coconut.abc.Sequence) and not _coconut.isinstance(row, (_coconut.str, _coconut.bytes)) and _coconut.len(row) >= 1:  #234 (line in Coconut source)
            op = row[0]  # pyright: ignore[reportGeneralTypeIssues]  #234 (line in Coconut source)
            rest = _coconut.list(row)[1:]  #234 (line in Coconut source)
            chars, width = _width(op)[0]  #235 (line in Coconut source)
            return (  #236 (line in Coconut source)
                _column_of(char - chars, rest, column + width) if char > chars  #237 (line in Coconut source)
                else column + (width if char == chars else columnsToCharOffset(char, op)))  #238 (line in Coconut source)


        raise _coconut.NotImplementedError  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    @_coconut_match_params('2 char, row, column', {"char": 'int', "row": '_coconut.typing.Sequence[SpanOp]', "column": 'int', "return": 'int'})  #232 (line in Coconut source)
    def _column_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #231 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #231 (line in Coconut source)
        while True:  #231 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #231 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #231 (line in Coconut source)
            if not _coconut_match_check_3:  #233 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("column" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #233 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("column")  #233 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 0):  #233 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_22  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_3 = True  #233 (line in Coconut source)
                if _coconut_match_check_3:  #233 (line in Coconut source)
                    column = _coconut_match_set_name_column  #233 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #233 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _column_of:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)

                    return column  #233 (line in Coconut source)

            if not _coconut_match_check_3:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("char" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("column" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_set_name_char = _coconut_match_args[0]  #234 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #234 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("column")  #234 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) >= 1):  #234 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_23[0]  #234 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_24  #234 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut.list(_coconut_match_temp_23)[1:]  #234 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_25  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_3 = True  #234 (line in Coconut source)
                if _coconut_match_check_3:  #234 (line in Coconut source)
                    char = _coconut_match_set_name_char  #234 (line in Coconut source)
                    op = _coconut_match_set_name_op  #234 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #234 (line in Coconut source)
                    column = _coconut_match_set_name_column  #234 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #234 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _column_of:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)

                    chars, width = _width(op)[0]  #235 (line in Coconut source)
                    if char > chars:  #237 (line in Coconut source)
                        try:  #237 (line in Coconut source)
                            _coconut_tre_check_0 = _column_of is _coconut_recursive_func_0  #237 (line in Coconut source)
                        except _coconut.NameError:  #237 (line in Coconut source)
                            _coconut_tre_check_0 = False  #237 (line in Coconut source)
                        if _coconut_tre_check_0:  #237 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(char - chars, rest, column + width)  #236 (line in Coconut source)
                            continue  #236 (line in Coconut source)
                        else:  #237 (line in Coconut source)
                            return _coconut_tail_call_of(_column_of)(char - chars, rest, column + width)  #237 (line in Coconut source)
                    return column + (width if char == chars else columnsToCharOffset(char, op))  #238 (line in Coconut source)



            if _coconut_match_check_3 is False:  #231 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _column_of:', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)
            return None  #231 (line in Coconut source)

    _coconut_recursive_func_0 = _column_of  #231 (line in Coconut source)



@_coconut_tco  #242 (line in Coconut source)
def limitAttrForDisplay(output: Output, attr: Attr) -> Attr:  #242 (line in Coconut source)
    """limitAttrForDisplay :: Output -> Attr -> Attr -- without colors that it can't show"""  #243 (line in Coconut source)
    _coconut_where_mode_0 = output.outputColorMode  #248 (line in Coconut source)


    if _coconut_where_mode_0 == FullColor():  #244 (line in Coconut source)
        return attr  #244 (line in Coconut source)
    return _coconut_tail_call_of(attr._replace)(  #244 (line in Coconut source)
        attrForeColor=_limited(_coconut_where_mode_0, attr.attrForeColor),  #245 (line in Coconut source)
        attrBackColor=_limited(_coconut_where_mode_0, attr.attrBackColor))  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitAttrForDisplay)  #242 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _limited(mode: ColorMode, color: MaybeDefault[Color]) -> MaybeDefault[Color]:  #251 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, FullColor, 'FullColor', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, NoColor, 'NoColor', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, ColorMode8, 'ColorMode8', 0)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, ColorMode16, 'ColorMode16', 0)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        if not (isinstance)(color, SetTo):  #253 (line in Coconut source)
            return color  #253 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(FullColor, _coconut.typing.cast(FullColor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #254 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_1):  #254 (line in Coconut source)
            return color  #254 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(NoColor, _coconut.typing.cast(NoColor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_2):  #255 (line in Coconut source)
            return Default()  #255 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(ColorMode8, _coconut.typing.cast(ColorMode8, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #256 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_3) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #256 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(SetTo)(color)[0]  #256 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ISOColor)  #256 (line in Coconut source)
            _coconut_case_n_0 = _coconut.fields_of(ISOColor)(_coconut_case_item_1)[0]  #256 (line in Coconut source)
            return SetTo(ISOColor(_coconut_case_n_0 % 8))  #256 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(ColorMode16, _coconut.typing.cast(ColorMode16, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #257 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_4) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #257 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(SetTo)(color)[0]  #257 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, ISOColor)  #257 (line in Coconut source)
            _coconut_case_n_1 = _coconut.fields_of(ISOColor)(_coconut_case_item_2)[0]  #257 (line in Coconut source)
            return SetTo(ISOColor(_coconut_case_n_1))  #257 (line in Coconut source)
        if _coconut.isinstance(mode, ColorMode240) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #258 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(SetTo)(color)[0]  #258 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, ISOColor)  #258 (line in Coconut source)
            _coconut_case_n_2 = _coconut.fields_of(ISOColor)(_coconut_case_item_3)[0]  #258 (line in Coconut source)
            return SetTo(ISOColor(_coconut_case_n_2))  #258 (line in Coconut source)
        if _coconut.isinstance(mode, ColorMode240) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #259 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(SetTo)(color)[0]  #259 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Color240)  #259 (line in Coconut source)
            _coconut_case_colors_0 = _coconut.fields_of(ColorMode240)(mode)[0]  #259 (line in Coconut source)
            _coconut_case_n_3 = _coconut.fields_of(Color240)(_coconut_case_item_4)[0]  #259 (line in Coconut source)
            if _coconut_case_n_3 <= _coconut_case_colors_0:  #259 (line in Coconut source)
                return SetTo(Color240(_coconut_case_n_3))  #259 (line in Coconut source)
        if _coconut.isinstance(mode, ColorMode240) and _coconut.isinstance(color, SetTo) and _coconut.bool():  #260 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(SetTo)(color)[0]  #260 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, RGBColor)  #260 (line in Coconut source)
            _coconut_case_colors_1 = _coconut.fields_of(ColorMode240)(mode)[0]  #260 (line in Coconut source)
            r = _coconut.fields_of(RGBColor)(_coconut_case_item_5)[0]  #260 (line in Coconut source)
            g = _coconut.fields_of(RGBColor)(_coconut_case_item_5)[1]  #260 (line in Coconut source)
            b = _coconut.fields_of(RGBColor)(_coconut_case_item_5)[2]  #260 (line in Coconut source)
            return _limited(ColorMode240(_coconut_case_colors_1), SetTo(color240(r, g, b)))  #260 (line in Coconut source)
        return Default()  #261 (line in Coconut source)


else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('1 mode, color', {"mode": 'ColorMode', "color": 'MaybeDefault[Color]', "return": 'MaybeDefault[Color]'})  #252 (line in Coconut source)
    def _limited(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #251 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #251 (line in Coconut source)
        while True:  #251 (line in Coconut source)
            _coconut_match_check_4 = False  # type: _coconut.bool  #251 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #251 (line in Coconut source)
            if not _coconut_match_check_4:  #253 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("color" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("color")  #253 (line in Coconut source)
                    _coconut_match_set_name_color = _coconut_match_temp_26  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_4 = True  #253 (line in Coconut source)
                if _coconut_match_check_4:  #253 (line in Coconut source)
                    color = _coconut_match_set_name_color  #253 (line in Coconut source)
                    if not (isinstance)(color, SetTo):  #253 (line in Coconut source)

                        return color  #253 (line in Coconut source)
                    else:  #253 (line in Coconut source)
                        _coconut_match_check_4 = False  #253 (line in Coconut source)

            if not _coconut_match_check_4:  #254 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("color" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #254 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("color")  #254 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, FullColor):  #254 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, FullColor, 'FullColor', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                        _coconut_match_set_name_color = _coconut_match_temp_28  #254 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #254 (line in Coconut source)
                            if not _coconut_match_kwargs:  #254 (line in Coconut source)
                                _coconut_match_check_4 = True  #254 (line in Coconut source)
                if _coconut_match_check_4:  #254 (line in Coconut source)
                    color = _coconut_match_set_name_color  #254 (line in Coconut source)

                    return color  #254 (line in Coconut source)

            if not _coconut_match_check_4:  #255 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
                if _coconut_match_args_len == 2:  #255 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #255 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, NoColor):  #255 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NoColor, 'NoColor', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #255 (line in Coconut source)
                            if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                _coconut_match_check_4 = True  #255 (line in Coconut source)
                if _coconut_match_check_4:  #255 (line in Coconut source)

                    return _coconut_tail_call_of(Default)()  #255 (line in Coconut source)

            if not _coconut_match_check_4:  #256 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #256 (line in Coconut source)
                if _coconut_match_args_len == 2:  #256 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #256 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #256 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_32, ColorMode8)) and (_coconut.isinstance(_coconut_match_temp_33, SetTo)):  #256 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, ColorMode8, 'ColorMode8', 0)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                        if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #256 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_35[0]  #256 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_36, ISOColor):  #256 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                                if _coconut_match_temp_37 is not None:  #256 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_37[0]  #256 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                        _coconut_match_check_4 = True  #256 (line in Coconut source)
                if _coconut_match_check_4:  #256 (line in Coconut source)
                    n = _coconut_match_set_name_n  #256 (line in Coconut source)

                    return _coconut_tail_call_of(SetTo)(ISOColor(n % 8))  #256 (line in Coconut source)

            if not _coconut_match_check_4:  #257 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #257 (line in Coconut source)
                if _coconut_match_args_len == 2:  #257 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #257 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #257 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_38, ColorMode16)) and (_coconut.isinstance(_coconut_match_temp_39, SetTo)):  #257 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, ColorMode16, 'ColorMode16', 0)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                        if (_coconut_match_temp_40 is not None) and (_coconut_match_temp_41 is not None):  #257 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41[0]  #257 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_42, ISOColor):  #257 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                                if _coconut_match_temp_43 is not None:  #257 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_43[0]  #257 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                        _coconut_match_check_4 = True  #257 (line in Coconut source)
                if _coconut_match_check_4:  #257 (line in Coconut source)
                    n = _coconut_match_set_name_n  #257 (line in Coconut source)

                    return _coconut_tail_call_of(SetTo)(ISOColor(n))  #257 (line in Coconut source)

            if not _coconut_match_check_4:  #258 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
                if _coconut_match_args_len == 2:  #258 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #258 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1]  #258 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_44, ColorMode240)) and (_coconut.isinstance(_coconut_match_temp_45, SetTo)):  #258 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                        if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_47 is not None):  #258 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47[0]  #258 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_48, ISOColor):  #258 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                                if _coconut_match_temp_49 is not None:  #258 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_49[0]  #258 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                        _coconut_match_check_4 = True  #258 (line in Coconut source)
                if _coconut_match_check_4:  #258 (line in Coconut source)
                    n = _coconut_match_set_name_n  #258 (line in Coconut source)

                    return _coconut_tail_call_of(SetTo)(ISOColor(n))  #258 (line in Coconut source)

            if not _coconut_match_check_4:  #259 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
                if _coconut_match_args_len == 2:  #259 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #259 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #259 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_50, ColorMode240)) and (_coconut.isinstance(_coconut_match_temp_51, SetTo)):  #259 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                        if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #259 (line in Coconut source)
                            _coconut_match_set_name_colors = _coconut_match_temp_52[0]  #259 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_53[0]  #259 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, Color240):  #259 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                                if _coconut_match_temp_55 is not None:  #259 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_55[0]  #259 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                        _coconut_match_check_4 = True  #259 (line in Coconut source)
                if _coconut_match_check_4:  #259 (line in Coconut source)
                    colors = _coconut_match_set_name_colors  #259 (line in Coconut source)
                    n = _coconut_match_set_name_n  #259 (line in Coconut source)
                    if n <= colors:  #259 (line in Coconut source)

                        return _coconut_tail_call_of(SetTo)(Color240(n))  #259 (line in Coconut source)
                    else:  #259 (line in Coconut source)
                        _coconut_match_check_4 = False  #259 (line in Coconut source)

            if not _coconut_match_check_4:  #260 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
                if _coconut_match_args_len == 2:  #260 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #260 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1]  #260 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_56, ColorMode240)) and (_coconut.isinstance(_coconut_match_temp_57, SetTo)):  #260 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, ColorMode240, 'ColorMode240', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                        if (_coconut_match_temp_58 is not None) and (_coconut_match_temp_59 is not None):  #260 (line in Coconut source)
                            _coconut_match_set_name_colors = _coconut_match_temp_58[0]  #260 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut_match_temp_59[0]  #260 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_60, RGBColor):  #260 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                                if _coconut_match_temp_61 is not None:  #260 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_61[0]  #260 (line in Coconut source)
                                    _coconut_match_set_name_g = _coconut_match_temp_61[1]  #260 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_61[2]  #260 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                        _coconut_match_check_4 = True  #260 (line in Coconut source)
                if _coconut_match_check_4:  #260 (line in Coconut source)
                    colors = _coconut_match_set_name_colors  #260 (line in Coconut source)
                    r = _coconut_match_set_name_r  #260 (line in Coconut source)
                    g = _coconut_match_set_name_g  #260 (line in Coconut source)
                    b = _coconut_match_set_name_b  #260 (line in Coconut source)

                    try:  #260 (line in Coconut source)
                        _coconut_tre_check_0 = _limited is _coconut_recursive_func_1  #260 (line in Coconut source)
                    except _coconut.NameError:  #260 (line in Coconut source)
                        _coconut_tre_check_0 = False  #260 (line in Coconut source)
                    if _coconut_tre_check_0:  #260 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(ColorMode240(colors), SetTo(color240(r, g, b)))  #260 (line in Coconut source)
                        continue  #260 (line in Coconut source)
                    else:  #260 (line in Coconut source)
                        return _coconut_tail_call_of(_limited)(ColorMode240(colors), SetTo(color240(r, g, b)))  #260 (line in Coconut source)


            if not _coconut_match_check_4:  #261 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
                if _coconut_match_args_len == 2:  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_4 = True  #261 (line in Coconut source)
                if _coconut_match_check_4:  #261 (line in Coconut source)

                    return _coconut_tail_call_of(Default)()  #261 (line in Coconut source)



            if _coconut_match_check_4 is False:  #251 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _limited:', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)
            return None  #251 (line in Coconut source)

    _coconut_recursive_func_1 = _limited  #251 (line in Coconut source)



__all__ = [  #264 (line in Coconut source)
    "Mode",  #265 (line in Coconut source)
    "AssumedState",  #266 (line in Coconut source)
    "initialAssumedState",  #267 (line in Coconut source)
    "Output",  #268 (line in Coconut source)
    "DisplayContext",  #269 (line in Coconut source)
    "displayContext",  #270 (line in Coconut source)
    "setCursorPos",  #271 (line in Coconut source)
    "hideCursor",  #272 (line in Coconut source)
    "showCursor",  #273 (line in Coconut source)
    "outputPicture",  #274 (line in Coconut source)
    "limitAttrForDisplay",  #275 (line in Coconut source)
    "Mouse",  #276 (line in Coconut source)
    "BracketedPaste",  #277 (line in Coconut source)
    "Focus",  #278 (line in Coconut source)
    "Hyperlink"]  #279 (line in Coconut source)
