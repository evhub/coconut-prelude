#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6183ddfb

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Brick/Animation/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Animation: widgets that change by themselves.

    clip = newClip_([str_("."), str_("o"), str_("O")])
    manager = await startAnimationManager(50, events, ident)
    # in an event handler, for a state with a Maybe[Animation] in it:
    await startAnimation(manager, pingPongClip(clip), 200, Loop(), field("spinner"))
    # and where it's drawn:
    renderAnimation(const(str_(" ")), state, state.spinner)

An animation manager sends the application events that change which frame is
shown; do what they say in appHandleEvent, for each AppEvent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.classes import liftIO  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.foldable import sequence_  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Brick.Animation.Clock import Offset  #22 (line in Coconut source)
from prelude.Brick.Animation.Clock import Time  #22 (line in Coconut source)
from prelude.Brick.Animation.Clock import addOffset  #22 (line in Coconut source)
from prelude.Brick.Animation.Clock import getTime  #22 (line in Coconut source)
from prelude.Brick.Animation.Clock import subtractTime  #22 (line in Coconut source)
from prelude.Brick.BChan import BChan  #23 (line in Coconut source)
from prelude.Brick.BChan import writeBChan  #23 (line in Coconut source)
from prelude.Brick.Types.EventM import EventM  #24 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #25 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #26 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #26 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #26 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import TChan  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newTChanIO  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import readTChan  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import writeTChan  #27 (line in Coconut source)
from prelude.Control.Lens.Prism import _Just  #28 (line in Coconut source)
from prelude.Control.Lens.Setter import assign  #29 (line in Coconut source)
from prelude.Control.Lens.Setter import modifying  #29 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #30 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #31 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Clip(_coconut.data_ops, _coconut.typing.Tuple['T.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_0], Widget[_coconut_typevar_N_0]], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_N_0]):  #34 (line in Coconut source)
        __match_args__ = ('frames',)  #34 (line in Coconut source)
        def __new__(cls, frames: 'T.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_0], Widget[_coconut_typevar_N_0]], ...]'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def frames(self) -> 'T.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_0], Widget[_coconut_typevar_N_0]], ...]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Clip(_coconut.typing.NamedTuple("Clip", [("frames", 'T.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_0], Widget[_coconut_typevar_N_0]], ...]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_N_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Clip(_coconut_data_fields_Clip[_coconut_typevar_S_0, _coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_N_0]):  #34 (line in Coconut source)
    """newtype Clip s n; instance Semigroup Clip -- frames, that are drawn from the application's state"""  #35 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('frames',)  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        frames: T.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_0], Widget[_coconut_typevar_N_0]], ...]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frames,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __mappend__(self, other: Clip[_coconut_typevar_S_0, _coconut_typevar_N_0]) -> Clip[_coconut_typevar_S_0, _coconut_typevar_N_0]:  #37 (line in Coconut source)
        return Clip(self.frames + other.frames)  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __add__(self, other: Clip[_coconut_typevar_S_0, _coconut_typevar_N_0]) -> Clip[_coconut_typevar_S_0, _coconut_typevar_N_0]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frames',))  #39 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #42 (line in Coconut source)

def newClip(frames: _coconut.typing.Iterable[(_coconut.typing.Callable[[_coconut_typevar_S_1], Widget[_coconut_typevar_N_1]])]) -> Clip[_coconut_typevar_S_1, _coconut_typevar_N_1]:  #42 (line in Coconut source)
    """newClip :: [s -> Widget n] -> Clip s n -- at least one"""  #43 (line in Coconut source)
    entries = tuple(frames)  #44 (line in Coconut source)
    if not entries:  #45 (line in Coconut source)
        raise ValueError("clip: got an empty list")  #46 (line in Coconut source)
    return Clip(entries)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newClip)  #42 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def newClip_(frames: _coconut.typing.Iterable[Widget[_coconut_typevar_N_2]]) -> Clip[T.Any, _coconut_typevar_N_2]:  #50 (line in Coconut source)
    """newClip_ :: [Widget n] -> Clip s n"""  #51 (line in Coconut source)
    return _coconut_tail_call_of(newClip)(map(const, frames))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newClip_)  #50 (line in Coconut source)


def clipLength(clip: Clip[T.Any, T.Any]) -> int:  #55 (line in Coconut source)
    """clipLength :: Clip s n -> Int"""  #56 (line in Coconut source)
    return len(clip.frames)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipLength)  #55 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #60 (line in Coconut source)

def pingPongClip(clip: Clip[_coconut_typevar_S_2, _coconut_typevar_N_3]) -> Clip[_coconut_typevar_S_2, _coconut_typevar_N_3]:  #60 (line in Coconut source)
    """pingPongClip :: Clip s n -> Clip s n -- forwards, and then backwards, for a Loop"""  #61 (line in Coconut source)
    return Clip(clip.frames + clip.frames[-2:0:-1])  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pingPongClip)  #60 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #65 (line in Coconut source)

def reverseClip(clip: Clip[_coconut_typevar_S_3, _coconut_typevar_N_4]) -> Clip[_coconut_typevar_S_3, _coconut_typevar_N_4]:  #65 (line in Coconut source)
    """reverseClip :: Clip s n -> Clip s n"""  #66 (line in Coconut source)
    return Clip(clip.frames[::-1])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseClip)  #65 (line in Coconut source)


class _coconut_union_RunMode(_coconut.union_base):  #70 (line in Coconut source)
    """data RunMode = Once | Loop"""  #71 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Once], _coconut.typing.Type[Loop]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RunMode]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('Once', 'Loop')  #70 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RunMode'))(_coconut_union_RunMode)  #70 (line in Coconut source)
class Once(_coconut_union_RunMode, _coconut.collections.namedtuple("Once", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class Loop(_coconut_union_RunMode, _coconut.collections.namedtuple("Loop", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)



if TYPE_CHECKING:  #70 (line in Coconut source)
    RunMode = Once | Loop  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_RunMode.__union_variants__ = (Once, Loop)  #70 (line in Coconut source)
    _coconut_union_RunMode.__union__ = _coconut_union_RunMode  #70 (line in Coconut source)
    RunMode = _coconut_union_RunMode  #70 (line in Coconut source)

_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_Animation(_coconut.typing.Tuple['int', 'int', 'Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_N_5]):  #76 (line in Coconut source)
        __match_args__ = ('animationFrameIndex', 'id', 'clip')  #76 (line in Coconut source)
        def __new__(cls, animationFrameIndex: 'int', id: 'int', clip: 'Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]'):  #76 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def animationFrameIndex(self) -> 'int':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def id(self) -> 'int':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def clip(self) -> 'Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_Animation(_coconut.typing.NamedTuple("Animation", [("animationFrameIndex", 'int'), ("id", 'int'), ("clip", 'Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]')]), _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_N_5]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class Animation(_coconut_data_fields_Animation[_coconut_typevar_S_4, _coconut_typevar_N_5], _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_N_5]):  #76 (line in Coconut source)
    """data Animation s n -- one that's running"""  #77 (line in Coconut source)


    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('animationFrameIndex', 'id', 'clip')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        animationFrameIndex: int  #76 (line in Coconut source)
        id: int  #76 (line in Coconut source)
        clip: Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (animationFrameIndex, id, clip,) = _coconut.data_field_getters(3)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('animationFrameIndex', 'id', 'clip'))  #76 (line in Coconut source)

_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def renderAnimation(fallback: _coconut.typing.Callable[[_coconut_typevar_S_5], Widget[_coconut_typevar_N_6]], state: _coconut_typevar_S_5, animation: Maybe[Animation[_coconut_typevar_S_5, _coconut_typevar_N_6]]) -> Widget[_coconut_typevar_N_6]:  #80 (line in Coconut source)
    """
    renderAnimation :: (s -> Widget n) -> s -> Maybe (Animation s n) -> Widget n
    -- the frame that it's at, or something else if it isn't running
    """  #84 (line in Coconut source)
    _coconut_case_match_to_0 = animation  #85 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_match_set_name_index = _coconut_sentinel  #86 (line in Coconut source)
        _coconut_match_set_name_frames = _coconut_sentinel  #86 (line in Coconut source)
        index = _coconut_sentinel  #86 (line in Coconut source)
        frames = _coconut_sentinel  #86 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #86 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #86 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #86 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Animation):  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Animation and _coconut.len(_coconut_match_temp_1) == 3 else _coconut_match_data_fields(_coconut_match_temp_1, Animation, 'Animation', 3)  #86 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #86 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_2[0]  #86 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[2]  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Clip):  #86 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Clip and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Clip, 'Clip', 1)  #86 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_frames = _coconut_match_temp_4[0]  #86 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #86 (line in Coconut source)
    if _coconut_case_match_check_0:  #86 (line in Coconut source)
        index = _coconut_match_set_name_index  #86 (line in Coconut source)
        frames = _coconut_match_set_name_frames  #86 (line in Coconut source)
    if _coconut_case_match_check_0 and not (index < len(frames)):  #86 (line in Coconut source)
        _coconut_case_match_check_0 = False  #86 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            assert index < len(frames)  #86 (line in Coconut source)
        return _coconut_tail_call_of(frames[index])(state)  #86 (line in Coconut source)
    return _coconut_tail_call_of(fallback)(state)  #87 (line in Coconut source)


# The manager:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAnimation)  #80 (line in Coconut source)


class _Running(_coconut.typing.NamedTuple("_Running", [("id", 'int'), ("frames", 'int'), ("frame", 'int'), ("milliseconds", 'int'), ("mode", 'RunMode'), ("where_", 'Traversal'), ("next_time", 'Time')])):  #93 (line in Coconut source)
    """An animation, and when it goes on."""  #94 (line in Coconut source)


    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('id', 'frames', 'frame', 'milliseconds', 'mode', 'where_', 'next_time')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        id: int  #93 (line in Coconut source)
        frames: int  #93 (line in Coconut source)
        frame: int  #93 (line in Coconut source)
        milliseconds: int  #93 (line in Coconut source)
        mode: RunMode  #93 (line in Coconut source)
        where_: Traversal  #93 (line in Coconut source)
        next_time: Time  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id, frames, frame, milliseconds, mode, where_, next_time,) = _coconut.data_field_getters(7)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id', 'frames', 'frame', 'milliseconds', 'mode', 'where_', 'next_time'))  #93 (line in Coconut source)

class _coconut_union__Request(_coconut.union_base):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Tick], _coconut.typing.Type[_Start], _coconut.typing.Type[_Stop], _coconut.typing.Type[_Shutdown]], ...]]'  #97 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Request]]'  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        _coconut_union_variants = ('_Tick', '_Start', '_Stop', '_Shutdown')  #97 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Request'))(_coconut_union__Request)  #97 (line in Coconut source)
class _Tick(_coconut_union__Request, _coconut.typing.NamedTuple("_Tick", [("now", 'Time')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('now',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        now: Time  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (now,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('now',))  #98 (line in Coconut source)
class _Start(_coconut_union__Request, _coconut.typing.NamedTuple("_Start", [("clip", 'Clip[T.Any, T.Any]'), ("milliseconds", 'int'), ("mode", 'RunMode'), ("where_", 'Traversal')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('clip', 'milliseconds', 'mode', 'where_')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        clip: Clip[T.Any, T.Any]  #99 (line in Coconut source)
        milliseconds: int  #99 (line in Coconut source)
        mode: RunMode  #99 (line in Coconut source)
        where_: Traversal  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clip, milliseconds, mode, where_,) = _coconut.data_field_getters(4)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clip', 'milliseconds', 'mode', 'where_'))  #99 (line in Coconut source)
class _Stop(_coconut_union__Request, _coconut.typing.NamedTuple("_Stop", [("id", 'int')]), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('id',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        id: int  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id',))  #100 (line in Coconut source)
class _Shutdown(_coconut_union__Request, _coconut.collections.namedtuple("_Shutdown", ()), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ()  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)



if TYPE_CHECKING:  #97 (line in Coconut source)
    _Request = _Tick | _Start | _Stop | _Shutdown  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _coconut_union__Request.__union_variants__ = (_Tick, _Start, _Stop, _Shutdown)  #97 (line in Coconut source)
    _coconut_union__Request.__union__ = _coconut_union__Request  #97 (line in Coconut source)
    _Request = _coconut_union__Request  #97 (line in Coconut source)

_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #104 (line in Coconut source)
if TYPE_CHECKING:  #104 (line in Coconut source)
    class _coconut_data_fields_AnimationManager(_coconut.typing.Tuple['TChan[_Request]', 'ThreadId'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_E_0, _coconut_typevar_N_7]):  #104 (line in Coconut source)
        __match_args__ = ('requests', 'ticker')  #104 (line in Coconut source)
        def __new__(cls, requests: 'TChan[_Request]', ticker: 'ThreadId') -> 'AnimationManager[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def requests(self) -> 'TChan[_Request]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def ticker(self) -> 'ThreadId':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    class _coconut_data_fields_AnimationManager(_coconut.typing.NamedTuple("AnimationManager", [("requests", 'TChan[_Request]'), ("ticker", 'ThreadId')]), _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_E_0, _coconut_typevar_N_7]):  #104 (line in Coconut source)
        __slots__ = ()  #104 (line in Coconut source)
class AnimationManager(_coconut_data_fields_AnimationManager[_coconut_typevar_S_6, _coconut_typevar_E_0, _coconut_typevar_N_7], _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_E_0, _coconut_typevar_N_7]):  #104 (line in Coconut source)
    """data AnimationManager s e n"""  #105 (line in Coconut source)

    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('requests', 'ticker')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        requests: TChan[_Request]  #104 (line in Coconut source)
        ticker: ThreadId  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requests, ticker,) = _coconut.data_field_getters(2)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)

    def __repr__(self) -> str:  #107 (line in Coconut source)
        return "<AnimationManager>"  #107 (line in Coconut source)


#: minTickTime :: Int -- in milliseconds

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requests', 'ticker'))  #107 (line in Coconut source)

minTickTime = 25  #111 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #114 (line in Coconut source)

@do  #114 (line in Coconut source)
async def startAnimationManager(  #115 (line in Coconut source)
    tick: int, events: BChan[_coconut_typevar_E_1], make_event: _coconut.typing.Callable[[EventM[_coconut_typevar_N_8, _coconut_typevar_S_7, Unit]], _coconut_typevar_E_1]  #116 (line in Coconut source)
    ) -> IO[AnimationManager[_coconut_typevar_S_7, _coconut_typevar_E_1, _coconut_typevar_N_8]]:  #117 (line in Coconut source)
    """
    startAnimationManager :: MonadIO m => Int -> BChan e -> (EventM n s () -> e) -> m (AnimationManager s e n)
    -- how often to look for frames that are due, in milliseconds
    """  #121 (line in Coconut source)
    if tick < minTickTime:  #122 (line in Coconut source)
        raise ValueError(f"startAnimationManager: tick duration too small (minimum is {minTickTime})")  #123 (line in Coconut source)
    requests: TChan[_Request] = await newTChanIO  #124 (line in Coconut source)
    await forkIO(_manage(requests, lambda action: writeBChan(events, make_event(action)), 1, ()))  #125 (line in Coconut source)
    ticker = await forkIO(getTime.__bind__(_coconut_partial(_tick, requests, Offset(tick))))  #126 (line in Coconut source)
    return pure(AnimationManager(requests, ticker))  #127 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(startAnimationManager)  #114 (line in Coconut source)


@do  #130 (line in Coconut source)
async def _tick(requests: TChan[_Request], every: Offset, target: Time) -> IO[Unit]:  #131 (line in Coconut source)
    now = await getTime  #132 (line in Coconut source)
    await atomically(writeTChan(requests, _Tick(now)))  #133 (line in Coconut source)
    following = addOffset(every, target)  #134 (line in Coconut source)
    await threadDelay(max(0, subtractTime(following, now).milliseconds) * 1000)  #135 (line in Coconut source)
    return _tick(requests, every, following)  #136 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tick)  #130 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    _Send = _coconut.TypeAliasType("_Send", '_coconut.typing.Callable[[EventM[T.Any, T.Any, Unit]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    _Send = _coconut_type_alias('_Send', '_coconut.typing.Callable[[EventM[T.Any, T.Any, Unit]], IO[Unit]]', _coconut.globals())  #139 (line in Coconut source)



@do  #142 (line in Coconut source)
async def _manage(requests: TChan[_Request], send: _Send, next_id: int, running: T.Tuple[_Running, ...]) -> IO[Unit]:  #143 (line in Coconut source)
    _coconut_case_match_to_1 = await atomically(readTChan(requests))  #144 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #145 (line in Coconut source)
        _coconut_match_set_name_clip = _coconut_sentinel  #145 (line in Coconut source)
        _coconut_match_set_name_milliseconds = _coconut_sentinel  #145 (line in Coconut source)
        _coconut_match_set_name_mode = _coconut_sentinel  #145 (line in Coconut source)
        _coconut_match_set_name_part = _coconut_sentinel  #145 (line in Coconut source)
        clip = _coconut_sentinel  #145 (line in Coconut source)
        milliseconds = _coconut_sentinel  #145 (line in Coconut source)
        mode = _coconut_sentinel  #145 (line in Coconut source)
        part = _coconut_sentinel  #145 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Start):  #145 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Start and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _Start, '_Start', 4)  #145 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #145 (line in Coconut source)
            _coconut_match_set_name_clip = _coconut_match_temp_5[0]  #145 (line in Coconut source)
            _coconut_match_set_name_milliseconds = _coconut_match_temp_5[1]  #145 (line in Coconut source)
            _coconut_match_set_name_mode = _coconut_match_temp_5[2]  #145 (line in Coconut source)
            _coconut_match_set_name_part = _coconut_match_temp_5[3]  #145 (line in Coconut source)
            _coconut_case_match_check_1 = True  #145 (line in Coconut source)
    if _coconut_case_match_check_1:  #145 (line in Coconut source)
        clip = _coconut_match_set_name_clip  #145 (line in Coconut source)
        milliseconds = _coconut_match_set_name_milliseconds  #145 (line in Coconut source)
        mode = _coconut_match_set_name_mode  #145 (line in Coconut source)
        part = _coconut_match_set_name_part  #145 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #145 (line in Coconut source)
        started = await getTime  #146 (line in Coconut source)
        await send(assign(part, Just(Animation(0, next_id, clip))))  #147 (line in Coconut source)
        return _manage(requests, send, next_id + 1, running + (_Running(  #148 (line in Coconut source)
            next_id, clipLength(clip), 0, milliseconds, mode, part, addOffset(Offset(milliseconds), started)),))  #149 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #151 (line in Coconut source)
            _coconut_match_set_name_number = _coconut_sentinel  #151 (line in Coconut source)
            number = _coconut_sentinel  #151 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Stop):  #151 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Stop and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Stop, '_Stop', 1)  #151 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #151 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_temp_6[0]  #151 (line in Coconut source)
                _coconut_case_match_check_1 = True  #151 (line in Coconut source)
        if _coconut_case_match_check_1:  #151 (line in Coconut source)
            number = _coconut_match_set_name_number  #151 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #151 (line in Coconut source)
            await sequence_([send(_cleared(a)) for a in running if a.id == number])  #152 (line in Coconut source)
            return _manage(requests, send, next_id, tuple((a for a in running if a.id != number)))  #153 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #154 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Shutdown):  #154 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Shutdown and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Shutdown, '_Shutdown', 0)  #154 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #154 (line in Coconut source)
                _coconut_case_match_check_1 = True  #154 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #154 (line in Coconut source)
            return send(sequence_(map(_cleared, running))) if running else pure(())  #155 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #156 (line in Coconut source)
            _coconut_match_set_name_now = _coconut_sentinel  #156 (line in Coconut source)
            now = _coconut_sentinel  #156 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Tick):  #156 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Tick and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Tick, '_Tick', 1)  #156 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #156 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_8[0]  #156 (line in Coconut source)
                _coconut_case_match_check_1 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_1:  #156 (line in Coconut source)
            now = _coconut_match_set_name_now  #156 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #156 (line in Coconut source)
            finished = [a for a in running if a.mode == Once() and a.frame == a.frames - 1 and a.next_time <= now]  #157 (line in Coconut source)
            going_on = [a for a in running if a not in finished]  #158 (line in Coconut source)
            due = [a for a in going_on if a.next_time <= now]  #159 (line in Coconut source)
            after = tuple((_advanced(now, a) if a in due else a for a in going_on))  #160 (line in Coconut source)
            changes = list(map(_cleared, finished)) + [_shown(a) for a in after if a.id in [x.id for x in due]]  #161 (line in Coconut source)
            if changes:  #162 (line in Coconut source)
                await send(sequence_(changes))  #163 (line in Coconut source)
            return _manage(requests, send, next_id, after)  #164 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #144 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Start) or _coconut.isinstance(_coconut_case_match_to_1, _Stop) or _coconut.isinstance(_coconut_case_match_to_1, _Shutdown) or _coconut.isinstance(_coconut_case_match_to_1, _Tick):  #144 (line in Coconut source)
                _coconut.match_already_handled()  #144 (line in Coconut source)
            else:  #144 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #144 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_manage)  #142 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _cleared(a: _Running) -> EventM[T.Any, T.Any, Unit]:  #167 (line in Coconut source)
    return _coconut_tail_call_of(assign)(a.where_, nothing)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleared)  #167 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _shown(a: _Running) -> EventM[T.Any, T.Any, Unit]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(_coconut_forward_compose(_Just, a.where_), _coconut.operator.methodcaller("_replace", animationFrameIndex=a.frame))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #170 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _advanced(now: Time, a: _Running) -> _Running:  #174 (line in Coconut source)
    """By as many frames as it has been long enough for."""  #175 (line in Coconut source)
    steps = 1 + subtractTime(now, a.next_time).milliseconds // a.milliseconds  #176 (line in Coconut source)
    frame = (a.frame + steps) % a.frames if a.mode == Loop() else min(a.frame + steps, a.frames - 1)  #177 (line in Coconut source)
    return _coconut_tail_call_of(a._replace)(frame=frame, next_time=addOffset(Offset(steps * a.milliseconds), a.next_time))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advanced)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _ask(manager: AnimationManager[T.Any, T.Any, T.Any], request: _Request) -> T.Any:  #181 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(atomically(writeTChan(manager.requests, request)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #181 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #185 (line in Coconut source)
_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def startAnimation(  #185 (line in Coconut source)
    manager: AnimationManager[_coconut_typevar_S_8, T.Any, _coconut_typevar_N_9], clip: Clip[_coconut_typevar_S_8, _coconut_typevar_N_9], milliseconds: int, mode: RunMode, where_: Traversal  #186 (line in Coconut source)
    ) -> EventM[_coconut_typevar_N_9, _coconut_typevar_S_8, Unit]:  #187 (line in Coconut source)
    """
    startAnimation :: MonadIO m => AnimationManager s e n -> Clip s n -> Integer -> RunMode ->
        Traversal' s (Maybe (Animation s n)) -> m ()
    -- with how long each frame is, and which part of the state says if it's running
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(manager, _Start(clip, milliseconds, mode, where_))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startAnimation)  #185 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #196 (line in Coconut source)
_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def stopAnimation(manager: AnimationManager[_coconut_typevar_S_9, T.Any, _coconut_typevar_N_10], animation: Animation[_coconut_typevar_S_9, _coconut_typevar_N_10]) -> EventM[_coconut_typevar_N_10, _coconut_typevar_S_9, Unit]:  #196 (line in Coconut source)
    """stopAnimation :: MonadIO m => AnimationManager s e n -> Animation s n -> m ()"""  #197 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(manager, _Stop(animation.id))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopAnimation)  #196 (line in Coconut source)


@do  #201 (line in Coconut source)
async def stopAnimationManager(manager: AnimationManager[T.Any, T.Any, T.Any]) -> IO[Unit]:  #202 (line in Coconut source)
    """stopAnimationManager :: MonadIO m => AnimationManager s e n -> m () -- and every animation"""  #203 (line in Coconut source)
    await killThread(manager.ticker)  #204 (line in Coconut source)
    return _ask(manager, _Shutdown())  #205 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopAnimationManager)  #201 (line in Coconut source)


__all__ = [  #208 (line in Coconut source)
    "Clip",  #209 (line in Coconut source)
    "newClip",  #210 (line in Coconut source)
    "newClip_",  #211 (line in Coconut source)
    "clipLength",  #212 (line in Coconut source)
    "pingPongClip",  #213 (line in Coconut source)
    "reverseClip",  #214 (line in Coconut source)
    "RunMode",  #215 (line in Coconut source)
    "Animation",  #216 (line in Coconut source)
    "renderAnimation",  #217 (line in Coconut source)
    "AnimationManager",  #218 (line in Coconut source)
    "minTickTime",  #219 (line in Coconut source)
    "startAnimationManager",  #220 (line in Coconut source)
    "startAnimation",  #221 (line in Coconut source)
    "stopAnimation",  #222 (line in Coconut source)
    "stopAnimationManager",  #223 (line in Coconut source)
    "Once",  #224 (line in Coconut source)
    "Loop"]  #225 (line in Coconut source)
