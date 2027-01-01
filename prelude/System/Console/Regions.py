#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1165f0bb

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/System/Console/Regions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
System.Console.Regions (the concurrent-output package): regions at the bottom
of the console, which threads can change at the same time, such as the progress
of downloads. What's written with prelude.System.Console.Concurrent scrolls up
above them.

    @do
    async def download(n: int) -> IO[Unit]:
        return withConsoleRegion(Linear(), region => progress(region, n))

    @do
    async def progress(region: ConsoleRegion, n: int) -> IO[Unit]:
        await setConsoleRegion(region, f"Download {n}")
        await replicateM_(n, threadDelay(1000000) `seqM` appendConsoleRegion(region, " ..."))
        return finishConsoleRegion(region, f"Download {n} done!")

    displayConsoleRegions(mapConcurrently_(download, [1, 2, 3]))

A region can also show an STM action's result, which changes as soon as
anything that it reads does:

    setConsoleRegion(region, consoleWidth.__fmap__(w => f"{w} columns"))

If stdout isn't a terminal, there are no regions, only what's finished.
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



import os as _os  #27 (line in Coconut source)
import re as _re  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #29 (line in Coconut source)

from prelude.base.classes import ByType  #31 (line in Coconut source)
from prelude.base.classes import bind  #31 (line in Coconut source)
from prelude.base.classes import liftIO  #31 (line in Coconut source)
from prelude.base.classes import pure  #31 (line in Coconut source)
from prelude.base.classes import seqM  #31 (line in Coconut source)
from prelude.base.do_notation import do  #32 (line in Coconut source)
from prelude.base.foldable import traverse  #33 (line in Coconut source)
from prelude.base.io import IO  #34 (line in Coconut source)
from prelude.base.io import unIO  #34 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import Nothing  #35 (line in Coconut source)
from prelude.base.types import Unit  #35 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #36 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #37 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #37 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #37 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import isEmptyTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import takeTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryReadTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import swapTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import TVar  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import modifyTVar  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVar  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #48 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #56 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #57 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #58 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #58 (line in Coconut source)
from prelude.Control.Monad.STM import check  #58 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #58 (line in Coconut source)
from prelude.Data.List import groupBy  #59 (line in Coconut source)
from prelude.Graphics.Text.Width import safeWcwidth  #60 (line in Coconut source)
from prelude.System.Console.ANSI import hGetTerminalSize  #61 (line in Coconut source)
from prelude.System.Console.ANSI import hSupportsANSI  #61 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearFromCursorToLineEndCode  #62 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearFromCursorToScreenEndCode  #62 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearLineCode  #62 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorDownCode  #62 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorForwardCode  #62 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorUpCode  #62 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import setCursorColumnCode  #62 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import setCursorPositionCode  #62 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import OutputBuffer  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import Outputable  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import StdHandle  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import StdOut  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import bufferOutputSTM  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import emitOutputBuffer  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import lockOutput  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import outputBufferWaiterSTM  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import toOutput  #72 (line in Coconut source)
from prelude.System.Console.Concurrent.Internal import waitCompleteLines  #72 (line in Coconut source)
from prelude.System.IO import stdout  #84 (line in Coconut source)


# Actions in both IO and STM:


@_coconut_tco  #90 (line in Coconut source)
def _lifted(stm: STM[T.Any], example: T.Any) -> T.Any:  #90 (line in Coconut source)
    if (isinstance)(example, STM):  #91 (line in Coconut source)
        return stm  #91 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(atomically(stm))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lifted)  #90 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def liftRegion(stm: STM[T.Any]) -> T.Any:  #95 (line in Coconut source)
    """
    class LiftRegion m where
        liftRegion :: STM a -> m a
    -- an action in STM, to change several regions at once, or in IO (or any other
    --  MonadIO)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("liftRegion", _coconut_partial(_lifted, stm))  #102 (line in Coconut source)


# Regions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRegion)  #95 (line in Coconut source)


class ConsoleRegion(_coconut.NamedTuple("ConsoleRegion", [("state", 'TVar[_Region]')])):  #108 (line in Coconut source)
    """
    newtype ConsoleRegion
    -- part of the console
    """  #112 (line in Coconut source)

    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('state',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        state: TVar[_Region]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #114 (line in Coconut source)
        return ((_coconut.isinstance)(other, ConsoleRegion) and self.state is other.state)  #115 (line in Coconut source)


    def __hash__(self) -> int:  #118 (line in Coconut source)
        return id(self.state)  #118 (line in Coconut source)


    def __repr__(self) -> str:  #120 (line in Coconut source)
        return "<ConsoleRegion>"  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state',))  #120 (line in Coconut source)

class _coconut_union_RegionLayout(_coconut.union_base):  #123 (line in Coconut source)
    """
    data RegionLayout = Linear | InLine ConsoleRegion
    -- where a region goes: on lines of its own, or after what's in another one
    """  #127 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    if TYPE_CHECKING:  #123 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Linear], _coconut.typing.Type[InLine]], ...]]'  #123 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RegionLayout]]'  #123 (line in Coconut source)
    else:  #123 (line in Coconut source)
        _coconut_union_variants = ('Linear', 'InLine')  #123 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RegionLayout = _coconut.class_named(_coconut_py_str('RegionLayout'))(_coconut_union_RegionLayout)  #123 (line in Coconut source)
class Linear(_coconut_union_RegionLayout, _coconut.collections.namedtuple("Linear", ()), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ()  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)

class InLine(_coconut_union_RegionLayout, _coconut.NamedTuple("InLine", [("parent", 'ConsoleRegion')]), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('parent',)  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        parent: ConsoleRegion  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parent,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parent',))  #129 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    RegionLayout: _coconut.typing.TypeAlias = Linear | InLine  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    _coconut_union_RegionLayout.__union_variants__ = (Linear, InLine)  #123 (line in Coconut source)
    _coconut_union_RegionLayout.__union__ = _coconut_union_RegionLayout  #123 (line in Coconut source)
    RegionLayout = _coconut_union_RegionLayout  #123 (line in Coconut source)

class RegionContent(_coconut.NamedTuple("RegionContent", [("content", 'STM[str]')])):  #132 (line in Coconut source)
    """
    newtype RegionContent = RegionContent (STM Text)
    """  #135 (line in Coconut source)


    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('content',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        content: STM[str]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #132 (line in Coconut source)

if TYPE_CHECKING:  #138 (line in Coconut source)
    ToRegionContent = _coconut.TypeAliasType("ToRegionContent", '_coconut.typing.Union[str, STM[str], Outputable, RegionContent]')  # type: _coconut.typing.TypeAlias  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    ToRegionContent = _coconut_type_alias('ToRegionContent', '_coconut.typing.Union[str, STM[str], Outputable, RegionContent]', _coconut.globals())  #138 (line in Coconut source)



if TYPE_CHECKING:  #141 (line in Coconut source)
    def toRegionContent(v: ToRegionContent) -> RegionContent:  #141 (line in Coconut source)
        """
    class ToRegionContent v where
        toRegionContent :: v -> RegionContent
    -- of a str, an action that gives one, or anything that's Outputable
    """  #141 (line in Coconut source)

        if _coconut.isinstance(v, RegionContent):  #148 (line in Coconut source)
            _coconut_case_v_0 = v  #148 (line in Coconut source)
            return _coconut_case_v_0  #148 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(STM, _coconut.typing.cast(STM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #149 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_0):  #149 (line in Coconut source)
            _coconut_case_v_1 = v  #149 (line in Coconut source)
            return RegionContent(_coconut_case_v_1)  #149 (line in Coconut source)
        return RegionContent(pure(toOutput(v)))  #150 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'ToRegionContent', "return": 'RegionContent'})  #141 (line in Coconut source)
    def toRegionContent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """
    class ToRegionContent v where
        toRegionContent :: v -> RegionContent
    -- of a str, an action that gives one, or anything that's Outputable
    """  #141 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #148 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, RegionContent):  #148 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_0  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                v = _coconut_match_set_name_v  #148 (line in Coconut source)

                return v  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #149 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, STM):  #149 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_1  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                v = _coconut_match_set_name_v  #149 (line in Coconut source)

                return RegionContent(v)  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #150 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_2  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                v = _coconut_match_set_name_v  #150 (line in Coconut source)

                return RegionContent(pure(toOutput(v)))  #150 (line in Coconut source)



        if _coconut_match_check_0 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toRegionContent', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




class _Region(_coconut.NamedTuple("_Region", [("content", 'STM[str]'), ("render", '_coconut.typing.Callable[[str], STM[str]]'), ("layout", 'RegionLayout'), ("children", '_coconut.typing.Sequence[ConsoleRegion]')])):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('content', 'render', 'layout', 'children')  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        content: STM[str]  #153 (line in Coconut source)
        render: _coconut.typing.Callable[[str], STM[str]]  #153 (line in Coconut source)
        layout: RegionLayout  #153 (line in Coconut source)
        children: _coconut.typing.Sequence[ConsoleRegion]  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content, render, layout, children,) = _coconut.data_field_getters(4)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content', 'render', 'layout', 'children'))  #153 (line in Coconut source)


#: regionList :: TMVar [ConsoleRegion] -- the regions that are shown, from the bottom up, or nothing at all
#:  outside of displayConsoleRegions. They can be put in another order, or taken out for a while
regionList: TMVar[_coconut.typing.Sequence[ConsoleRegion]] = unIO(newEmptyTMVarIO)  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _change(region: ConsoleRegion, func: _coconut.typing.Callable[[_Region], _Region]) -> STM[Unit]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(region.state, func)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #166 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _change_list(func: _coconut.typing.Callable[[_coconut.typing.Sequence[ConsoleRegion]], _coconut.typing.Sequence[ConsoleRegion]]) -> STM[Unit]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(tryReadTMVar(regionList).__bind__)(_coconut_partial(_changed, func))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_list)  #170 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def _changed(func: _coconut.typing.Callable[[_coconut.typing.Sequence[ConsoleRegion]], _coconut.typing.Sequence[ConsoleRegion]], regions: Maybe[_coconut.typing.Sequence[ConsoleRegion]]) -> STM[Unit]:  #174 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #174 (line in Coconut source)
            if _coconut.isinstance(regions, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(regions, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #174 (line in Coconut source)
                pass  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(regions)  #174 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(regions, Just):  #179 (line in Coconut source)
            _coconut_case_regions_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(regions))[0]  #179 (line in Coconut source)
            return swapTMVar(regionList, func(_coconut_case_regions_0)).__fmap__(const(()))  #179 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #180 (line in Coconut source)
        if _coconut.is_instance(regions, _coconut_case_instance_1):  #180 (line in Coconut source)
            return pure(())  #180 (line in Coconut source)


        raise _coconut.NotImplementedError  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_match_params('2 func, regions', {"func": '_coconut.typing.Callable[[_coconut.typing.Sequence[ConsoleRegion]], _coconut.typing.Sequence[ConsoleRegion]]', "regions": 'Maybe[_coconut.typing.Sequence[ConsoleRegion]]', "return": 'STM[Unit]'})  #174 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if not _coconut_match_check_1:  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #179 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_regions = _coconut_match_temp_4[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_1 = True  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #179 (line in Coconut source)
                        _coconut_match_check_1 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                func = _coconut_match_set_name_func  #179 (line in Coconut source)
                regions = _coconut_match_set_name_regions  #179 (line in Coconut source)

                return _coconut_tail_call_of(swapTMVar(regionList, func(regions)).__fmap__)(const(()))  #179 (line in Coconut source)

        if not _coconut_match_check_1:  #180 (line in Coconut source)
            if _coconut_match_args_len == 2:  #180 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #180 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_1 = True  #180 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #180 (line in Coconut source)
                        _coconut_match_check_1 = None  #180 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Nothing, 'Nothing', 0, ())  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #180 (line in Coconut source)



        if not _coconut_match_check_1:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #174 (line in Coconut source)




@do  #183 (line in Coconut source)
@_coconut_lazy_annotated  #184 (line in Coconut source)
async def _rendered(region: ConsoleRegion) -> STM[str]:  #184 (line in Coconut source)
    """What a region shows, with the regions in it."""  #185 (line in Coconut source)
    r = await readTVar(region.state)  #186 (line in Coconut source)
    content = await r.content  #187 (line in Coconut source)
    children = await traverse(_rendered, r.children)  #188 (line in Coconut source)
    return r.render("".join([content, *children]))  #189 (line in Coconut source)



@_coconut_tco  #192 (line in Coconut source)
def newConsoleRegion(  #192 (line in Coconut source)
    layout: RegionLayout,  #193 (line in Coconut source)
    v: ToRegionContent  #194 (line in Coconut source)
    ) -> T.Any:  #195 (line in Coconut source)
    """
    newConsoleRegion :: (LiftRegion m, ToRegionContent v) => RegionLayout -> v -> m ConsoleRegion
    -- a region that isn't shown, unless it's put in regionList
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(liftRegion)(  #200 (line in Coconut source)
        newTVar(  #201 (line in Coconut source)
            _Region(toRegionContent(v).content, pure, layout, ())  #202 (line in Coconut source)
        ).__fmap__(ConsoleRegion))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newConsoleRegion)  #192 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def openConsoleRegion(layout: RegionLayout) -> T.Any:  #207 (line in Coconut source)
    """
    openConsoleRegion :: LiftRegion m => RegionLayout -> m ConsoleRegion
    -- an empty region, which is shown
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(liftRegion)(_opened(layout))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openConsoleRegion)  #207 (line in Coconut source)


@do  #215 (line in Coconut source)
@_coconut_lazy_annotated  #216 (line in Coconut source)
async def _opened(layout: RegionLayout) -> STM[ConsoleRegion]:  #216 (line in Coconut source)
    region = await newConsoleRegion(layout, "")  #217 (line in Coconut source)
    await (  #218 (line in Coconut source)
        _change(layout.parent, lambda r: r._replace(children=(*r.children, region)))  #219 (line in Coconut source)
        if (_coconut.isinstance)(layout, InLine)  #220 (line in Coconut source)
        else _change_list(lambda regions: [region, *regions]))  #221 (line in Coconut source)
    return pure(region)  #223 (line in Coconut source)



@_coconut_tco  #226 (line in Coconut source)
def closeConsoleRegion(region: ConsoleRegion) -> T.Any:  #226 (line in Coconut source)
    """
    closeConsoleRegion :: LiftRegion m => ConsoleRegion -> m ()
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(liftRegion)(_closed(region))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeConsoleRegion)  #226 (line in Coconut source)


@do  #233 (line in Coconut source)
@_coconut_lazy_annotated  #234 (line in Coconut source)
async def _closed(region: ConsoleRegion) -> STM[Unit]:  #234 (line in Coconut source)
    await _change_list(_coconut_partial(_without, region))  #235 (line in Coconut source)
    layout = (await readTVar(region.state)).layout  #236 (line in Coconut source)
    return (  #237 (line in Coconut source)
        _change(  #238 (line in Coconut source)
            layout.parent, lambda r: r._replace(children=_without(region, r.children)))  #239 (line in Coconut source)
        if (_coconut.isinstance)(layout, InLine)  #241 (line in Coconut source)
        else pure(()))  #242 (line in Coconut source)



def _without(region: ConsoleRegion, regions: _coconut.typing.Sequence[ConsoleRegion]) -> _coconut.typing.Sequence[ConsoleRegion]:  #246 (line in Coconut source)
    return tuple((r for r in regions if r != region))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #246 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def withConsoleRegion(layout: RegionLayout, use: _coconut.typing.Callable[[ConsoleRegion], T.Any]) -> T.Any:  #250 (line in Coconut source)
    """
    withConsoleRegion :: (MonadIO m, MonadMask m) => RegionLayout -> (ConsoleRegion -> m a) -> m a
    -- an action with a region that's closed when it's over
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #255 (line in Coconut source)
        liftIO(atomically(_opened(layout))),  #256 (line in Coconut source)
        lambda region: liftIO(atomically(_closed(region))),  #257 (line in Coconut source)
        use)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConsoleRegion)  #250 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def setConsoleRegion(region: ConsoleRegion, v: ToRegionContent) -> T.Any:  #262 (line in Coconut source)
    r"""
    setConsoleRegion :: (ToRegionContent v, LiftRegion m) => ConsoleRegion -> v -> m ()
    -- it can have several lines, or lines that are too long for the console, which go
    --  on in the next; and colors, from setSGRCode, but no other escape codes
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(liftRegion)(_change(region, _coconut.operator.methodcaller("_replace", content=toRegionContent(v).content)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setConsoleRegion)  #262 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def appendConsoleRegion(region: ConsoleRegion, v: _coconut.typing.Union[str, Outputable]) -> T.Any:  #271 (line in Coconut source)
    """
    appendConsoleRegion :: (Outputable v, LiftRegion m) => ConsoleRegion -> v -> m ()
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(liftRegion)(  #275 (line in Coconut source)
        _change(  #276 (line in Coconut source)
            region,  #277 (line in Coconut source)
            lambda r: r._replace(content=r.content.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: toOutput(v)}, 2, ()))))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendConsoleRegion)  #271 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def finishConsoleRegion(region: ConsoleRegion, v: _coconut.typing.Union[str, Outputable]) -> T.Any:  #283 (line in Coconut source)
    """
    finishConsoleRegion :: (Outputable v, LiftRegion m) => ConsoleRegion -> v -> m ()
    -- closes a region, and writes a line above the others
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(liftRegion)(  #288 (line in Coconut source)
        (seqM)  #289 (line in Coconut source)
        (  #288 (line in Coconut source)
        _closed(region), bufferOutputSTM(StdOut(), toOutput(v) + "\n")))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finishConsoleRegion)  #283 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def getConsoleRegion(region: ConsoleRegion) -> T.Any:  #293 (line in Coconut source)
    """
    getConsoleRegion :: LiftRegion m => ConsoleRegion -> m Text
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(liftRegion)(readTVar(region.state).__bind__(((lambda _coconut_obj: _coconut_obj.content) if TYPE_CHECKING else _coconut.operator.attrgetter("content"))))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getConsoleRegion)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def tuneDisplay(region: ConsoleRegion, func: _coconut.typing.Callable[[str], STM[str]]) -> T.Any:  #300 (line in Coconut source)
    """
    tuneDisplay :: LiftRegion m => ConsoleRegion -> (Text -> STM Text) -> m ()
    -- changes how a region's content is shown, after any other changes, such as with
    --  s => consoleWidth.__fmap__(w => s.rjust(w))
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(liftRegion)(  #306 (line in Coconut source)
        _change(  #307 (line in Coconut source)
            region,  #308 (line in Coconut source)
            lambda r: r._replace(render=(lambda s: (bind)(r.render(s), func)))))  #309 (line in Coconut source)


# The console:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tuneDisplay)  #300 (line in Coconut source)


_size: TVar[(_coconut.typing.Tuple[int, int])] = unIO(newTVarIO((25, 80)))  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)

#: consoleHeight :: STM Int
consoleHeight: STM[int] = readTVar(_size).__fmap__(_coconut.operator.itemgetter((0)))  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #320 (line in Coconut source)

#: consoleWidth :: STM Int -- (one less than it is on Windows, where the last column makes a new line)
if TYPE_CHECKING:  #323 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(width - 1 if _os.name == "nt" else width) for [_coconut_wildcard, width] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #324 (line in Coconut source)
else:  #323 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #323 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)
        if TYPE_CHECKING:  #323 (line in Coconut source)
            _coconut_match_set_name_width = _coconut.unmatched  #323 (line in Coconut source)
            width = _coconut.unmatched  #324 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, width))', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[0]  #323 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, width))', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)
        _coconut_match_set_name_width = _coconut_match_temp_7[1]  #323 (line in Coconut source)
        if _coconut_match_kwargs:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, width))', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)
        width = _coconut_match_set_name_width  #323 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #323 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, width))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #323 (line in Coconut source)
        return width - 1 if _os.name == "nt" else width  #324 (line in Coconut source)

consoleWidth: STM[int] = readTVar(_size).__fmap__(  #323 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(width - 1 if _os.name == "nt" else width) for [_coconut_wildcard, width] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #323 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def _measured(size: Maybe[(_coconut.typing.Tuple[int, int])]) -> IO[Unit]:  #328 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #328 (line in Coconut source)
        writeTVar(_size, size.x) if (isinstance)(size, Just) else pure(()))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measured)  #328 (line in Coconut source)


_measure: IO[Unit] = IO(lambda: unIO(hGetTerminalSize(stdout))).__bind__(_measured)  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _keep_measuring() -> IO[Unit]:  #336 (line in Coconut source)
    return _coconut_tail_call_of(((seqM)(threadDelay(250000), _measure)  #337 (line in Coconut source)
        ).__bind__)(lambda _: _keep_measuring())  #338 (line in Coconut source)


# Lines:


#: Escape codes, and characters with what's put on top of them
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_measuring)  #336 (line in Coconut source)


_TOKENS = _re.compile(  #345 (line in Coconut source)
    "\n|\x1b\\[[^\x40-\x7e]*[\x40-\x7e]|\x1b\\][^\x07]*\x07|.[\u0300-\u036f\u200d\ufe0f]*",  #346 (line in Coconut source)
    _re.DOTALL)  #347 (line in Coconut source)

_RESET = "\x1b[0m"  #350 (line in Coconut source)


def _styled(style: str, token: str) -> str:  #353 (line in Coconut source)
    """The colors after a token, as the escape codes that give them."""  #354 (line in Coconut source)
    return (  #355 (line in Coconut source)
        style if not (token.startswith("\x1b[") and token.endswith("m"))  #356 (line in Coconut source)
        else "" if token in (_RESET, "\x1b[m")  #357 (line in Coconut source)
        else style + token)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styled)  #353 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def _width(token: str) -> int:  #362 (line in Coconut source)
    """How many columns a token takes."""  #363 (line in Coconut source)
    if token[0].isprintable():  #364 (line in Coconut source)
        return _coconut_tail_call_of(safeWcwidth)(token[0])  #364 (line in Coconut source)
    return 0  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #362 (line in Coconut source)


class _Wrap(_coconut.NamedTuple("_Wrap", [("lines", '_coconut.typing.Sequence[str]'), ("line", 'str'), ("style", 'str'), ("width", 'int')])):  #367 (line in Coconut source)
    """Lines that are done, and one that isn't, with its colors and width."""  #368 (line in Coconut source)


    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ('lines', 'line', 'style', 'width')  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        lines: _coconut.typing.Sequence[str]  #367 (line in Coconut source)
        line: str  #367 (line in Coconut source)
        style: str  #367 (line in Coconut source)
        width: int  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines, line, style, width,) = _coconut.data_field_getters(4)  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines', 'line', 'style', 'width'))  #367 (line in Coconut source)

def calcLines(text: str, width: int) -> _coconut.typing.Sequence[str]:  #371 (line in Coconut source)
    """
    calcLines :: Text -> Width -> [Text]
    -- the lines that a text takes on a console, each of which starts and ends
    --  without any colors
    """  #376 (line in Coconut source)
    _coconut_where_done_0: _Wrap = reduce(  #382 (line in Coconut source)
        _coconut_partial(_wrap, width), _TOKENS.findall(text), _Wrap((), "", "", 0))  #383 (line in Coconut source)


    return (  #377 (line in Coconut source)
        [text,] if width < 1 or not text  #378 (line in Coconut source)
        else _coconut_where_done_0.lines if _coconut_where_done_0.lines and not _coconut_where_done_0.width  #379 (line in Coconut source)
        else [*_coconut_where_done_0.lines, _finished(_coconut_where_done_0)])  #380 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(calcLines)  #371 (line in Coconut source)


def _finished(w: _Wrap) -> str:  #387 (line in Coconut source)
    return w.line + (_RESET if w.style else "")  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #387 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _wrap(width: int, w: _Wrap, token: str) -> _Wrap:  #390 (line in Coconut source)
    while True:  #390 (line in Coconut source)
        if token == "\n":  #391 (line in Coconut source)
            return _Wrap((*w.lines, _finished(w)), w.style, w.style, 0)  #391 (line in Coconut source)
        if w.width and w.width + _width(token) > width:  #393 (line in Coconut source)
            try:  #392 (line in Coconut source)
                _coconut_tre_check_0 = _wrap is _coconut_recursive_func_0  #392 (line in Coconut source)
            except _coconut.NameError:  #392 (line in Coconut source)
                _coconut_tre_check_0 = False  #392 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #392 (line in Coconut source)
                (width, w, token,) = (width, _wrap(width, w, "\n"), token,)  #392 (line in Coconut source)
                continue  #392 (line in Coconut source)
            else:  #392 (line in Coconut source)
                return _coconut_tail_call_of(_wrap)(width, _wrap(width, w, "\n"), token)  #392 (line in Coconut source)
        return _Wrap(  #394 (line in Coconut source)
                w.lines, w.line + token, _styled(w.style, token), w.width + _width(token))  #395 (line in Coconut source)
        return None  #390 (line in Coconut source)




_coconut_recursive_func_0 = _wrap  #390 (line in Coconut source)
#:  character takes two columns
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrap)  #390 (line in Coconut source)


#: What's in a column: what has to be written for it, its colors, and what it's part of, if a
if TYPE_CHECKING:  #402 (line in Coconut source)
    _Cell = _coconut.TypeAliasType("_Cell", '(_coconut.typing.Tuple[str, str, str])')  # type: _coconut.typing.TypeAlias  #402 (line in Coconut source)
else:  #402 (line in Coconut source)
    _Cell = _coconut_type_alias('_Cell', '(_coconut.typing.Tuple[str, str, str])', _coconut.globals())  #402 (line in Coconut source)



def _cells(line: str) -> _coconut.typing.Sequence[_Cell]:  #405 (line in Coconut source)
    _coconut_where_tokens_0 = _TOKENS.findall(line)  #412 (line in Coconut source)


    return ([cell  #407 (line in Coconut source)
            for token, style in zip(_coconut_where_tokens_0, scan(_styled, _coconut_where_tokens_0, ""))  #408 (line in Coconut source)
            for cell in [(token, style, ""), ("", style, token)][:_width(token)]])  #409 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #405 (line in Coconut source)


class _Pen(_coconut.NamedTuple("_Pen", [("text", 'str'), ("style", 'str')])):  #415 (line in Coconut source)
    """What's been written of a line, and the colors that are on after that."""  #416 (line in Coconut source)


    __slots__ = ()  #415 (line in Coconut source)
    _coconut_is_data = True  #415 (line in Coconut source)
    __match_args__ = ('text', 'style')  #415 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #415 (line in Coconut source)
    def __eq__(self, other):  #415 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #415 (line in Coconut source)
    def __hash__(self):  #415 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #415 (line in Coconut source)
    if not TYPE_CHECKING:  #415 (line in Coconut source)
        text: str  #415 (line in Coconut source)
        style: str  #415 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #415 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #415 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #415 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #415 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #415 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, style,) = _coconut.data_field_getters(2)  #415 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #415 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'style'))  #415 (line in Coconut source)

def _write_cell(pen: _Pen, cell: _Cell) -> _Pen:  #419 (line in Coconut source)
    _coconut_where_text_0, _coconut_where_style_0, _coconut_where___0 = cell  #423 (line in Coconut source)


    return (_Pen(pen.text + _coconut_where_text_0, _coconut_where_style_0) if _coconut_where_style_0 == pen.style  #420 (line in Coconut source)
        else _Pen(pen.text + (_RESET if pen.style else "") + _coconut_where_style_0 + _coconut_where_text_0, _coconut_where_style_0))  #421 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_cell)  #419 (line in Coconut source)


def _drawn(cells: _coconut.typing.Iterable[_Cell]) -> str:  #426 (line in Coconut source)
    _coconut_where_pen_0: _Pen = reduce(_write_cell, cells, _Pen("", ""))  #427 (line in Coconut source)


    return _coconut_where_pen_0.text + (_RESET if _coconut_where_pen_0.style else "")  #426 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #426 (line in Coconut source)


def _passed(cells: _coconut.typing.Sequence[_Cell]) -> str:  #430 (line in Coconut source)
    """Moves past what's there already, or writes it again if that's shorter."""  #431 (line in Coconut source)
    return min(cursorForwardCode(len(cells)), _drawn(cells), key=len)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #430 (line in Coconut source)


if TYPE_CHECKING:  #435 (line in Coconut source)
    _Change = _coconut.TypeAliasType("_Change", '(_coconut.typing.Tuple[bool, _Cell])')  # type: _coconut.typing.TypeAlias  #435 (line in Coconut source)
else:  #435 (line in Coconut source)
    _Change = _coconut_type_alias('_Change', '(_coconut.typing.Tuple[bool, _Cell])', _coconut.globals())  #435 (line in Coconut source)



@_coconut_tco  #438 (line in Coconut source)
def _run_drawn(run: _coconut.typing.Sequence[_Change]) -> str:  #438 (line in Coconut source)
    return _coconut_tail_call_of((_drawn if run[0][0] else _passed))([cell for _, cell in run])  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_drawn)  #438 (line in Coconut source)


def calcLineUpdate(old: str, new: str) -> str:  #442 (line in Coconut source)
    """
    calcLineUpdate :: Text -> Text -> Text
    -- what turns a line on the console into another, if it's written from the start
    --  of the line: it goes past what stays the same
    """  #447 (line in Coconut source)
    _coconut_where_old_cells_0 = _cells(old)  #456 (line in Coconut source)
    _coconut_where_new_cells_0 = _cells(new)  #457 (line in Coconut source)
    _coconut_where_changes_0: _coconut.typing.Sequence[_Change] = [  #458 (line in Coconut source)
        (i >= len(_coconut_where_old_cells_0) or cell != _coconut_where_old_cells_0[i], cell)  #459 (line in Coconut source)
        for i, cell in enumerate(_coconut_where_new_cells_0)]  #460 (line in Coconut source)
    if TYPE_CHECKING:  #462 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(a == b) for [a, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [b, _coconut_wildcard] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #462 (line in Coconut source)
    else:  #462 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #462 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #462 (line in Coconut source)
            if TYPE_CHECKING:  #462 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #462 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #462 (line in Coconut source)
                a = _coconut.unmatched  #462 (line in Coconut source)
                b = _coconut.unmatched  #462 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #462 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #462 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #462 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, _), (b, _))', _coconut_match_args, _coconut_match_kwargs)  #462 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #462 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[1]  #462 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #462 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, _), (b, _))', _coconut_match_args, _coconut_match_kwargs)  #462 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #462 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, _), (b, _))', _coconut_match_args, _coconut_match_kwargs)  #462 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_8[0]  #462 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_9[0]  #462 (line in Coconut source)
            if _coconut_match_kwargs:  #462 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, _), (b, _))', _coconut_match_args, _coconut_match_kwargs)  #462 (line in Coconut source)
            a = _coconut_match_set_name_a  #462 (line in Coconut source)
            b = _coconut_match_set_name_b  #462 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #462 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, _), (b, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #462 (line in Coconut source)
            return a == b  #462 (line in Coconut source)

    _coconut_where_runs_0: _coconut.typing.Sequence[_coconut.typing.Sequence[_Change]] = groupBy((((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(a == b) for [a, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [b, _coconut_wildcard] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _coconut_where_changes_0)  #462 (line in Coconut source)
    _coconut_where_last_change_0 = len(_coconut_where_new_cells_0) - (  #463 (line in Coconut source)
        len(_coconut_where_runs_0[-1]) if _coconut_where_runs_0 and not _coconut_where_runs_0[-1][0][0] else 0)  #464 (line in Coconut source)


    return (  #448 (line in Coconut source)
        "".join(map(_run_drawn, _coconut_where_runs_0 if not _coconut_where_runs_0 or _coconut_where_runs_0[-1][0][0] else _coconut_where_runs_0[:-1]))  #449 (line in Coconut source)
        + (  #450 (line in Coconut source)
            _passed(_coconut_where_new_cells_0[_coconut_where_last_change_0:]) + clearFromCursorToLineEndCode  #451 (line in Coconut source)
            if len(_coconut_where_old_cells_0) > len(_coconut_where_new_cells_0)  #452 (line in Coconut source)
            else ""))  #453 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(calcLineUpdate)  #442 (line in Coconut source)


def _line_update(below: int, old: str, new: str) -> str:  #468 (line in Coconut source)
    """Changes the line that's so many lines up, and comes back to where the cursor was."""  #469 (line in Coconut source)
    return (  #470 (line in Coconut source)
        "" if old == new  #471 (line in Coconut source)
        else "".join([  #472 (line in Coconut source)
            cursorUpCode(below),  #473 (line in Coconut source)
            calcLineUpdate(old, new),  #474 (line in Coconut source)
            cursorDownCode(below),  #475 (line in Coconut source)
            setCursorColumnCode(0)]))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_update)  #468 (line in Coconut source)


def _each_changed(old: _coconut.typing.Sequence[str], new: _coconut.typing.Sequence[str]) -> str:  #481 (line in Coconut source)
    return "".join(  #481 (line in Coconut source)
        [_line_update(len(new) - i, o, n) for i, (o, n) in enumerate(zip(old, new))])  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_changed)  #481 (line in Coconut source)


def _all_lines(lines: _coconut.typing.Sequence[str]) -> str:  #486 (line in Coconut source)
    return "".join([line + "\n" for line in lines])  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_lines)  #486 (line in Coconut source)


def changedLines(old: _coconut.typing.Sequence[str], new: _coconut.typing.Sequence[str]) -> str:  #489 (line in Coconut source)
    """
    changedLines :: [Text] -> [Text] -> Text
    -- what turns the lines at the bottom of a console, above the cursor, into others
    """  #493 (line in Coconut source)
    _coconut_where_more_0 = len(new) - len(old)  #502 (line in Coconut source)


    # Showing regions:


    #: whether displayConsoleRegions is about to be over
    return (  #494 (line in Coconut source)
        _all_lines(new[len(new) - _coconut_where_more_0:]) + _each_changed(  #495 (line in Coconut source)
            [*old, *new[len(new) - _coconut_where_more_0:]], new)  #496 (line in Coconut source)
        if _coconut_where_more_0 > 0  #498 (line in Coconut source)
        else (setCursorColumnCode(0) + cursorUpCode(1) + clearLineCode) * -  #499 (line in Coconut source)
        _coconut_where_more_0 + _each_changed(old[:len(new)], new))  #500 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(changedLines)  #489 (line in Coconut source)


_ending: TVar[bool] = unIO(newTVarIO(False))  #509 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #509 (line in Coconut source)

#: how many times something has waited to be shown, and how many of those are done
_asked: TVar[int] = unIO(newTVarIO(0))  #512 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #512 (line in Coconut source)
_shown: TVar[int] = unIO(newTVarIO(0))  #513 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #513 (line in Coconut source)


class _Screen(_coconut.NamedTuple("_Screen", [("lines", '_coconut.typing.Sequence[str]'), ("width", 'int'), ("asked", 'int')])):  #516 (line in Coconut source)
    """What the regions look like, and who has been waiting for that."""  #517 (line in Coconut source)


    __slots__ = ()  #516 (line in Coconut source)
    _coconut_is_data = True  #516 (line in Coconut source)
    __match_args__ = ('lines', 'width', 'asked')  #516 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #516 (line in Coconut source)
    def __eq__(self, other):  #516 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #516 (line in Coconut source)
    def __hash__(self):  #516 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #516 (line in Coconut source)
    if not TYPE_CHECKING:  #516 (line in Coconut source)
        lines: _coconut.typing.Sequence[str]  #516 (line in Coconut source)
        width: int  #516 (line in Coconut source)
        asked: int  #516 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #516 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #516 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #516 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #516 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #516 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines, width, asked,) = _coconut.data_field_getters(3)  #516 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #516 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines', 'width', 'asked'))  #516 (line in Coconut source)

class _News(_coconut.NamedTuple("_News", [("screen", '_Screen'), ("output", '_coconut.typing.Optional[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]'), ("ending", 'bool')])):  #520 (line in Coconut source)
    """What has to be shown next."""  #521 (line in Coconut source)


    __slots__ = ()  #520 (line in Coconut source)
    _coconut_is_data = True  #520 (line in Coconut source)
    __match_args__ = ('screen', 'output', 'ending')  #520 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #520 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #520 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #520 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #520 (line in Coconut source)
    def __eq__(self, other):  #520 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #520 (line in Coconut source)
    def __hash__(self):  #520 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #520 (line in Coconut source)
    if not TYPE_CHECKING:  #520 (line in Coconut source)
        screen: _Screen  #520 (line in Coconut source)
        output: _coconut.typing.Optional[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]  #520 (line in Coconut source)
        ending: bool  #520 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #520 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #520 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #520 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #520 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #520 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (screen, output, ending,) = _coconut.data_field_getters(3)  #520 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #520 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('screen', 'output', 'ending'))  #520 (line in Coconut source)

@do  #524 (line in Coconut source)
@_coconut_lazy_annotated  #525 (line in Coconut source)
async def _looks() -> STM[_Screen]:  #525 (line in Coconut source)
    """What the regions should look like now."""  #526 (line in Coconut source)
    regions = await readTMVar(regionList)  #527 (line in Coconut source)
    width = await consoleWidth  #528 (line in Coconut source)
    height = await consoleHeight  #529 (line in Coconut source)
    texts = await traverse(_rendered, regions)  #530 (line in Coconut source)
    lines = (tuple)(flatten((calcLines(text, width) for text in reversed(texts))))  #531 (line in Coconut source)
    asked = await readTVar(_asked)  #532 (line in Coconut source)
    return pure(_Screen(lines[max(0, len(lines) - height + 1):], width, asked))  #533 (line in Coconut source)



@do  #536 (line in Coconut source)
@_coconut_lazy_annotated  #537 (line in Coconut source)
async def _news(old: _Screen) -> STM[_News]:  #537 (line in Coconut source)
    """Waits for something to show."""  #538 (line in Coconut source)
    output: _coconut.typing.Optional[(_coconut.typing.Tuple[StdHandle, OutputBuffer])] = await (  #539 (line in Coconut source)
        (orElse)(outputBufferWaiterSTM(waitCompleteLines), pure(None)))  #540 (line in Coconut source)
    new = await _looks()  #542 (line in Coconut source)
    ending = await readTVar(_ending)  #543 (line in Coconut source)
    await check(output is not None or ending or new != old)  #544 (line in Coconut source)
    return pure(_News(new, output, ending))  #545 (line in Coconut source)



@_coconut_tco  #548 (line in Coconut source)
def _put(text: str) -> IO[Unit]:  #548 (line in Coconut source)
    return _coconut_tail_call_of(emitOutputBuffer)(StdOut(), OutputBuffer(text))  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #548 (line in Coconut source)


@do  #551 (line in Coconut source)
@_coconut_lazy_annotated  #552 (line in Coconut source)
async def _display(is_terminal: bool, old: _Screen) -> IO[Unit]:  #552 (line in Coconut source)
    """Shows everything that changes, until it's over."""  #553 (line in Coconut source)
    screen, output, ending = await atomically(_news(old))  #554 (line in Coconut source)
    await (_drawn_news if is_terminal else _only_output)(old, screen, output)  #555 (line in Coconut source)
    await atomically(writeTVar(_shown, screen.asked))  #556 (line in Coconut source)
    return pure(()) if ending and output is None else _display(is_terminal, screen)  #557 (line in Coconut source)



@_coconut_tco  #560 (line in Coconut source)
def _only_output(  #560 (line in Coconut source)
    _old: _Screen,  #561 (line in Coconut source)
    _new: _Screen,  #562 (line in Coconut source)
    output: _coconut.typing.Optional[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]  #563 (line in Coconut source)
    ) -> IO[Unit]:  #564 (line in Coconut source)
    if output is None:  #565 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #565 (line in Coconut source)
    return _coconut_tail_call_of(emitOutputBuffer)(*output)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_output)  #560 (line in Coconut source)


if TYPE_CHECKING:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def _drawn_news(old: _Screen, new: _Screen, output: _coconut.typing.Optional[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]) -> IO[Unit]:  #568 (line in Coconut source)
        """
    Draws the console again if its width has changed, since that can have moved the cursor;
    writes output above the regions; or only changes them.
    """  #568 (line in Coconut source)

        if new.width != old.width:  #578 (line in Coconut source)
            return ((seqM)(  #581 (line in Coconut source)
                (seqM)(  #580 (line in Coconut source)
                _put(setCursorPositionCode(0, 0) + clearFromCursorToScreenEndCode),  #579 (line in Coconut source)
                _only_output(old, new, output)),  #580 (line in Coconut source)
                _put(setCursorColumnCode(0) + _all_lines(new.lines))))  #581 (line in Coconut source)
        if output is None:  #583 (line in Coconut source)
            return _put(changedLines(old.lines, new.lines))  #583 (line in Coconut source)
        return (  #584 (line in Coconut source)
            (seqM)(  #590 (line in Coconut source)
            (seqM)(  #589 (line in Coconut source)
            _put(  #585 (line in Coconut source)
                (cursorUpCode(len(old.lines)) if old.lines else "")  #586 (line in Coconut source)
                + clearFromCursorToScreenEndCode),  #587 (line in Coconut source)
            emitOutputBuffer(*output)),  #589 (line in Coconut source)
            _put(setCursorColumnCode(0) + _all_lines(new.lines))))  #590 (line in Coconut source)


else:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    @_coconut_match_params('0 old, new, output', {"old": '_Screen', "new": '_Screen', "output": '_coconut.typing.Optional[(_coconut.typing.Tuple[StdHandle, OutputBuffer])]', "return": 'IO[Unit]'})  #568 (line in Coconut source)
    def _drawn_news(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)
        """
    Draws the console again if its width has changed, since that can have moved the cursor;
    writes output above the regions; or only changes them.
    """  #568 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #568 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #568 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #568 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #568 (line in Coconut source)
        if not _coconut_match_check_2:  #578 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #578 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("old" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("output" in _coconut_match_kwargs)):  #578 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("old")  #578 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #578 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("output")  #578 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_10  #578 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_11  #578 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_temp_12  #578 (line in Coconut source)
                if not _coconut_match_kwargs:  #578 (line in Coconut source)
                    _coconut_match_check_2 = True  #578 (line in Coconut source)
            if _coconut_match_check_2:  #578 (line in Coconut source)
                old = _coconut_match_set_name_old  #578 (line in Coconut source)
                new = _coconut_match_set_name_new  #578 (line in Coconut source)
                output = _coconut_match_set_name_output  #578 (line in Coconut source)
                if new.width != old.width:  #578 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(  #581 (line in Coconut source)
                        (seqM)(  #580 (line in Coconut source)
                        _put(setCursorPositionCode(0, 0) + clearFromCursorToScreenEndCode),  #579 (line in Coconut source)
                        _only_output(old, new, output)),  #580 (line in Coconut source)
                        _put(setCursorColumnCode(0) + _all_lines(new.lines)))  #581 (line in Coconut source)
                else:  #578 (line in Coconut source)
                    _coconut_match_check_2 = False  #578 (line in Coconut source)

        if not _coconut_match_check_2:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #583 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("old" not in _coconut_match_kwargs) and ("new" not in _coconut_match_kwargs):  #583 (line in Coconut source)
                if _coconut_match_args[2] is None:  #583 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[0]  #583 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_args[1]  #583 (line in Coconut source)
                    if not _coconut_match_kwargs:  #583 (line in Coconut source)
                        _coconut_match_check_2 = True  #583 (line in Coconut source)
            if _coconut_match_check_2:  #583 (line in Coconut source)
                old = _coconut_match_set_name_old  #583 (line in Coconut source)
                new = _coconut_match_set_name_new  #583 (line in Coconut source)

                return _coconut_tail_call_of(_put)(changedLines(old.lines, new.lines))  #583 (line in Coconut source)

        if not _coconut_match_check_2:  #584 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #584 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("old" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("output" in _coconut_match_kwargs)):  #584 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("old")  #584 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #584 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("output")  #584 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_13  #584 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_14  #584 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_temp_15  #584 (line in Coconut source)
                if not _coconut_match_kwargs:  #584 (line in Coconut source)
                    _coconut_match_check_2 = True  #584 (line in Coconut source)
            if _coconut_match_check_2:  #584 (line in Coconut source)
                old = _coconut_match_set_name_old  #584 (line in Coconut source)
                new = _coconut_match_set_name_new  #584 (line in Coconut source)
                output = _coconut_match_set_name_output  #584 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #590 (line in Coconut source)
                    (seqM)(  #589 (line in Coconut source)
                    _put(  #585 (line in Coconut source)
                        (cursorUpCode(len(old.lines)) if old.lines else "")  #586 (line in Coconut source)
                        + clearFromCursorToScreenEndCode),  #587 (line in Coconut source)
                    emitOutputBuffer(*output)),  #589 (line in Coconut source)
                    _put(setCursorColumnCode(0) + _all_lines(new.lines)))  #590 (line in Coconut source)



        if _coconut_match_check_2 is False:  #568 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn_news', _coconut_match_args, _coconut_match_kwargs)  #568 (line in Coconut source)




@_coconut_tco  #594 (line in Coconut source)
def displayConsoleRegions(m: T.Any) -> T.Any:  #594 (line in Coconut source)
    """
    displayConsoleRegions :: (MonadIO m, MonadMask m) => m a -> m a
    -- shows regions during an action. It has the console meanwhile (see lockOutput),
    --  so only what's written with outputConcurrent and createProcessConcurrent is
    --  shown, above the regions
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(liftIO(atomically(isEmptyTMVar(regionList))).__bind__)(  #601 (line in Coconut source)
        lambda inactive: lockOutput(  #602 (line in Coconut source)
            bracket(liftIO(_started()), lambda d: liftIO(_stopped(d)), const(m))  #603 (line in Coconut source)
        ) if inactive else m)  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayConsoleRegions)  #594 (line in Coconut source)


@do  #608 (line in Coconut source)
@_coconut_lazy_annotated  #609 (line in Coconut source)
async def _started() -> IO[(_coconut.typing.Tuple[Async[Unit], Async[Unit]])]:  #609 (line in Coconut source)
    is_terminal = await hSupportsANSI(stdout)  #610 (line in Coconut source)
    await (_measure if is_terminal else pure(()))  #611 (line in Coconut source)
    await atomically((seqM)(writeTVar(_ending, False), putTMVar(regionList, ())))  #612 (line in Coconut source)
    start = await atomically(_looks())  #613 (line in Coconut source)
    measuring = await async_(_keep_measuring() if is_terminal else pure(()))  #614 (line in Coconut source)
    display = await async_(_display(is_terminal, start))  #615 (line in Coconut source)
    return pure((display, measuring))  #616 (line in Coconut source)



@_coconut_tco  #619 (line in Coconut source)
def _stopped(threads: (_coconut.typing.Tuple[Async[Unit], Async[Unit]])) -> IO[Unit]:  #619 (line in Coconut source)
    _coconut_where_display_0, _coconut_where_measuring_0 = threads  #626 (line in Coconut source)


    return _coconut_tail_call_of(uninterruptibleMask_)(  #619 (line in Coconut source)
        (seqM)(  #624 (line in Coconut source)
        (seqM)(  #623 (line in Coconut source)
        (seqM)((seqM)  #622 (line in Coconut source)
        (  #619 (line in Coconut source)
        atomically(writeTVar(_ending, True)),  #620 (line in Coconut source)
        wait(_coconut_where_display_0)),  #621 (line in Coconut source)
        cancel(_coconut_where_measuring_0)),  #622 (line in Coconut source)
        atomically(takeTMVar(regionList))),  #623 (line in Coconut source)
        pure(())))  #624 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopped)  #619 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #630 (line in Coconut source)

@do  #629 (line in Coconut source)
@_coconut_lazy_annotated  #630 (line in Coconut source)
async def waitDisplayChange(m: STM[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #630 (line in Coconut source)
    """
    waitDisplayChange :: STM a -> IO a
    -- runs m, and waits until the changes that it makes to regions have been shown
    """  #634 (line in Coconut source)
    result, ticket = await atomically(_ask(m))  #635 (line in Coconut source)
    await atomically(  #636 (line in Coconut source)
        (orElse)(  #638 (line in Coconut source)
        readTVar(_shown).__bind__(lambda shown: check(shown >= ticket)),  #637 (line in Coconut source)
        isEmptyTMVar(regionList).__bind__(check)))  #638 (line in Coconut source)
    return pure(result)  #640 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #644 (line in Coconut source)

@do  #643 (line in Coconut source)
@_coconut_lazy_annotated  #644 (line in Coconut source)
async def _ask(m: STM[_coconut_typevar_A_1]) -> STM[(_coconut.typing.Tuple[_coconut_typevar_A_1, int])]:  #644 (line in Coconut source)
    result = await m  #645 (line in Coconut source)
    ticket = await readTVar(_asked)  #646 (line in Coconut source)
    await writeTVar(_asked, ticket + 1)  #647 (line in Coconut source)
    return pure((result, ticket + 1))  #648 (line in Coconut source)



__all__ = [  #651 (line in Coconut source)
    "appendConsoleRegion",  #652 (line in Coconut source)
    "calcLines",  #653 (line in Coconut source)
    "calcLineUpdate",  #654 (line in Coconut source)
    "changedLines",  #655 (line in Coconut source)
    "closeConsoleRegion",  #656 (line in Coconut source)
    "consoleHeight",  #657 (line in Coconut source)
    "ConsoleRegion",  #658 (line in Coconut source)
    "consoleWidth",  #659 (line in Coconut source)
    "displayConsoleRegions",  #660 (line in Coconut source)
    "finishConsoleRegion",  #661 (line in Coconut source)
    "getConsoleRegion",  #662 (line in Coconut source)
    "InLine",  #663 (line in Coconut source)
    "liftRegion",  #664 (line in Coconut source)
    "Linear",  #665 (line in Coconut source)
    "newConsoleRegion",  #666 (line in Coconut source)
    "openConsoleRegion",  #667 (line in Coconut source)
    "RegionContent",  #668 (line in Coconut source)
    "RegionLayout",  #669 (line in Coconut source)
    "regionList",  #670 (line in Coconut source)
    "setConsoleRegion",  #671 (line in Coconut source)
    "ToRegionContent",  #672 (line in Coconut source)
    "toRegionContent",  #673 (line in Coconut source)
    "tuneDisplay",  #674 (line in Coconut source)
    "waitDisplayChange",  #675 (line in Coconut source)
    "withConsoleRegion"]  #676 (line in Coconut source)
