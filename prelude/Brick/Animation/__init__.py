#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x839644df

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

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
    class _coconut_data_fields_Clip(_coconut.NamedTuple("Clip", [("frames", 'T.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_0], Widget[_coconut_typevar_N_0]], ...]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_N_0]):  #34 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        frames: T.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_0], Widget[_coconut_typevar_N_0]], ...]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frames,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __mappend__(self, other: Clip[T.Any, T.Any]) -> Clip[_coconut_typevar_S_0, _coconut_typevar_N_0]:  #37 (line in Coconut source)
        return Clip(  #37 (line in Coconut source)
            self.frames + other.frames)  #38 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __add__(self, other: Clip[T.Any, T.Any]) -> Clip[_coconut_typevar_S_0, _coconut_typevar_N_0]:  #41 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frames',))  #41 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #44 (line in Coconut source)

def newClip(frames: _coconut.typing.Iterable[(_coconut.typing.Callable[[_coconut_typevar_S_1], Widget[_coconut_typevar_N_1]])]) -> Clip[_coconut_typevar_S_1, _coconut_typevar_N_1]:  #44 (line in Coconut source)
    """newClip :: [s -> Widget n] -> Clip s n -- at least one"""  #45 (line in Coconut source)
    entries = tuple(frames)  #46 (line in Coconut source)
    if not entries:  #47 (line in Coconut source)
        raise ValueError("clip: got an empty list")  #48 (line in Coconut source)
    return Clip(entries)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newClip)  #44 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def newClip_(frames: _coconut.typing.Iterable[Widget[_coconut_typevar_N_2]]) -> Clip[T.Any, _coconut_typevar_N_2]:  #52 (line in Coconut source)
    """newClip_ :: [Widget n] -> Clip s n"""  #53 (line in Coconut source)
    return _coconut_tail_call_of(newClip)(map(const, frames))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newClip_)  #52 (line in Coconut source)


def clipLength(clip: Clip[T.Any, T.Any]) -> int:  #57 (line in Coconut source)
    """clipLength :: Clip s n -> Int"""  #58 (line in Coconut source)
    return len(clip.frames)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipLength)  #57 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #62 (line in Coconut source)

def pingPongClip(clip: Clip[_coconut_typevar_S_2, _coconut_typevar_N_3]) -> Clip[_coconut_typevar_S_2, _coconut_typevar_N_3]:  #62 (line in Coconut source)
    """pingPongClip :: Clip s n -> Clip s n -- forwards, and then backwards, for a Loop"""  #63 (line in Coconut source)
    return Clip(clip.frames + clip.frames[-2:0:-1])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pingPongClip)  #62 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #67 (line in Coconut source)

def reverseClip(clip: Clip[_coconut_typevar_S_3, _coconut_typevar_N_4]) -> Clip[_coconut_typevar_S_3, _coconut_typevar_N_4]:  #67 (line in Coconut source)
    """reverseClip :: Clip s n -> Clip s n"""  #68 (line in Coconut source)
    return Clip(clip.frames[::-1])  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseClip)  #67 (line in Coconut source)


class _coconut_union_RunMode(_coconut.union_base):  #72 (line in Coconut source)
    """data RunMode = Once | Loop"""  #73 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Once], _coconut.typing.Type[Loop]], ...]]'  #72 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RunMode]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('Once', 'Loop')  #72 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RunMode = _coconut.class_named(_coconut_py_str('RunMode'))(_coconut_union_RunMode)  #72 (line in Coconut source)
class Once(_coconut_union_RunMode, _coconut.collections.namedtuple("Once", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

class Loop(_coconut_union_RunMode, _coconut.collections.namedtuple("Loop", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)



if TYPE_CHECKING:  #72 (line in Coconut source)
    RunMode: _coconut.typing.TypeAlias = Once | Loop  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union_RunMode.__union_variants__ = (Once, Loop)  #72 (line in Coconut source)
    _coconut_union_RunMode.__union__ = _coconut_union_RunMode  #72 (line in Coconut source)
    RunMode = _coconut_union_RunMode  #72 (line in Coconut source)

_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Animation(_coconut.typing.Tuple['int', 'int', 'Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_N_5]):  #78 (line in Coconut source)
        __match_args__ = ('animationFrameIndex', 'id', 'clip')  #78 (line in Coconut source)
        def __new__(cls, animationFrameIndex: 'int', id: 'int', clip: 'Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def animationFrameIndex(self) -> 'int':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def id(self) -> 'int':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def clip(self) -> 'Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Animation(_coconut.NamedTuple("Animation", [("animationFrameIndex", 'int'), ("id", 'int'), ("clip", 'Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]')]), _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_N_5]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Animation(_coconut_data_fields_Animation[_coconut_typevar_S_4, _coconut_typevar_N_5], _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_N_5]):  #78 (line in Coconut source)
    """data Animation s n -- one that's running"""  #79 (line in Coconut source)


    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('animationFrameIndex', 'id', 'clip')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        animationFrameIndex: int  #78 (line in Coconut source)
        id: int  #78 (line in Coconut source)
        clip: Clip[_coconut_typevar_S_4, _coconut_typevar_N_5]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (animationFrameIndex, id, clip,) = _coconut.data_field_getters(3)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('animationFrameIndex', 'id', 'clip'))  #78 (line in Coconut source)

_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def renderAnimation(  #82 (line in Coconut source)
    fallback: _coconut.typing.Callable[[_coconut_typevar_S_5], Widget[_coconut_typevar_N_6]],  #83 (line in Coconut source)
    state: _coconut_typevar_S_5,  #84 (line in Coconut source)
    animation: Maybe[Animation[_coconut_typevar_S_5, _coconut_typevar_N_6]]  #85 (line in Coconut source)
    ) -> Widget[_coconut_typevar_N_6]:  #86 (line in Coconut source)
    """
    renderAnimation :: (s -> Widget n) -> s -> Maybe (Animation s n) -> Widget n
    -- the frame that it's at, or something else if it isn't running
    """  #90 (line in Coconut source)
    _coconut_case_match_to_0 = animation  #91 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_match_set_name_index = _coconut.unmatched  #92 (line in Coconut source)
        _coconut_match_set_name_frames = _coconut.unmatched  #92 (line in Coconut source)
        index = _coconut.unmatched  #92 (line in Coconut source)
        frames = _coconut.unmatched  #92 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #92 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #92 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #92 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Animation):  #92 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Animation and _coconut.len(_coconut_match_temp_1) == 3 else _coconut_match_data_fields(_coconut_match_temp_1, Animation, 'Animation', 3)  #92 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #92 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_2[0]  #92 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[2]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Clip):  #92 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Clip and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Clip, 'Clip', 1)  #92 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #92 (line in Coconut source)
                            _coconut_match_set_name_frames = _coconut_match_temp_4[0]  #92 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #92 (line in Coconut source)
    if _coconut_case_match_check_0:  #92 (line in Coconut source)
        index = _coconut_match_set_name_index  #92 (line in Coconut source)
        frames = _coconut_match_set_name_frames  #92 (line in Coconut source)
    if _coconut_case_match_check_0 and not (index < len(frames)):  #92 (line in Coconut source)
        _coconut_case_match_check_0 = False  #92 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            assert index < len(frames)  #92 (line in Coconut source)
        return _coconut_tail_call_of(frames[  #92 (line in Coconut source)
            index])(state)  #93 (line in Coconut source)
    return _coconut_tail_call_of(fallback)(state)  #95 (line in Coconut source)


# The manager:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAnimation)  #82 (line in Coconut source)


class _Running(_coconut.NamedTuple("_Running", [("id", 'int'), ("frames", 'int'), ("frame", 'int'), ("milliseconds", 'int'), ("mode", 'RunMode'), ("where_", 'Traversal'), ("next_time", 'Time')])):  #101 (line in Coconut source)
    """An animation, and when it goes on."""  #110 (line in Coconut source)


    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('id', 'frames', 'frame', 'milliseconds', 'mode', 'where_', 'next_time')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        id: int  #101 (line in Coconut source)
        frames: int  #101 (line in Coconut source)
        frame: int  #101 (line in Coconut source)
        milliseconds: int  #101 (line in Coconut source)
        mode: RunMode  #101 (line in Coconut source)
        where_: Traversal  #101 (line in Coconut source)
        next_time: Time  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id, frames, frame, milliseconds, mode, where_, next_time,) = _coconut.data_field_getters(7)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id', 'frames', 'frame', 'milliseconds', 'mode', 'where_', 'next_time'))  #101 (line in Coconut source)

class _coconut_union__Request(_coconut.union_base):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Tick], _coconut.typing.Type[_Start], _coconut.typing.Type[_Stop], _coconut.typing.Type[_Shutdown]], ...]]'  #113 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Request]]'  #113 (line in Coconut source)
    else:  #113 (line in Coconut source)
        _coconut_union_variants = ('_Tick', '_Start', '_Stop', '_Shutdown')  #113 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Request = _coconut.class_named(_coconut_py_str('_Request'))(_coconut_union__Request)  #113 (line in Coconut source)
class _Tick(_coconut_union__Request, _coconut.NamedTuple("_Tick", [("now", 'Time')]), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('now',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        now: Time  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (now,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('now',))  #114 (line in Coconut source)

class _Start(_coconut_union__Request, _coconut.NamedTuple("_Start", [("clip", 'Clip[T.Any, T.Any]'), ("milliseconds", 'int'), ("mode", 'RunMode'), ("where_", 'Traversal')]), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('clip', 'milliseconds', 'mode', 'where_')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        clip: Clip[T.Any, T.Any]  #116 (line in Coconut source)
        milliseconds: int  #116 (line in Coconut source)
        mode: RunMode  #116 (line in Coconut source)
        where_: Traversal  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clip, milliseconds, mode, where_,) = _coconut.data_field_getters(4)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clip', 'milliseconds', 'mode', 'where_'))  #116 (line in Coconut source)

class _Stop(_coconut_union__Request, _coconut.NamedTuple("_Stop", [("id", 'int')]), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('id',)  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        id: int  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id',))  #123 (line in Coconut source)
class _Shutdown(_coconut_union__Request, _coconut.collections.namedtuple("_Shutdown", ()), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ()  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)



if TYPE_CHECKING:  #113 (line in Coconut source)
    _Request: _coconut.typing.TypeAlias = _Tick | _Start | _Stop | _Shutdown  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    _coconut_union__Request.__union_variants__ = (_Tick, _Start, _Stop, _Shutdown)  #113 (line in Coconut source)
    _coconut_union__Request.__union__ = _coconut_union__Request  #113 (line in Coconut source)
    _Request = _coconut_union__Request  #113 (line in Coconut source)

_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #127 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    class _coconut_data_fields_AnimationManager(_coconut.typing.Tuple['TChan[_Request]', 'ThreadId'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_E_0, _coconut_typevar_N_7]):  #127 (line in Coconut source)
        __match_args__ = ('requests', 'ticker')  #127 (line in Coconut source)
        def __new__(cls, requests: 'TChan[_Request]', ticker: 'ThreadId') -> 'AnimationManager[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def requests(self) -> 'TChan[_Request]':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def ticker(self) -> 'ThreadId':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    class _coconut_data_fields_AnimationManager(_coconut.NamedTuple("AnimationManager", [("requests", 'TChan[_Request]'), ("ticker", 'ThreadId')]), _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_E_0, _coconut_typevar_N_7]):  #127 (line in Coconut source)
        __slots__ = ()  #127 (line in Coconut source)
class AnimationManager(_coconut_data_fields_AnimationManager[_coconut_typevar_S_6, _coconut_typevar_E_0, _coconut_typevar_N_7], _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_E_0, _coconut_typevar_N_7]):  #127 (line in Coconut source)
    """data AnimationManager s e n"""  #128 (line in Coconut source)

    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('requests', 'ticker')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        requests: TChan[_Request]  #127 (line in Coconut source)
        ticker: ThreadId  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requests, ticker,) = _coconut.data_field_getters(2)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

    def __repr__(self) -> str:  #130 (line in Coconut source)
        return "<AnimationManager>"  #130 (line in Coconut source)


    #: minTickTime :: Int -- in milliseconds

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requests', 'ticker'))  #130 (line in Coconut source)

minTickTime = 25  #134 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #138 (line in Coconut source)

@do  #137 (line in Coconut source)
@_coconut_lazy_annotated  #138 (line in Coconut source)
async def startAnimationManager(  #138 (line in Coconut source)
    tick: int,  #139 (line in Coconut source)
    events: BChan[_coconut_typevar_E_1],  #140 (line in Coconut source)
    make_event: _coconut.typing.Callable[[EventM[_coconut_typevar_N_8, _coconut_typevar_S_7, Unit]], _coconut_typevar_E_1]  #141 (line in Coconut source)
    ) -> IO[AnimationManager[_coconut_typevar_S_7, _coconut_typevar_E_1, _coconut_typevar_N_8]]:  #142 (line in Coconut source)
    """
    startAnimationManager :: MonadIO m => Int -> BChan e -> (EventM n s () -> e) -> m (AnimationManager s e n)
    -- how often to look for frames that are due, in milliseconds
    """  #146 (line in Coconut source)
    if tick < minTickTime:  #147 (line in Coconut source)
        raise ValueError(  #148 (line in Coconut source)
            f"startAnimationManager: tick duration too small (minimum is {minTickTime})")  #149 (line in Coconut source)
    requests: TChan[_Request] = await newTChanIO  #151 (line in Coconut source)
    await forkIO(  #152 (line in Coconut source)
        _manage(requests, lambda action: writeBChan(events, make_event(action)), 1, ()))  #153 (line in Coconut source)
    ticker = await forkIO(getTime.__bind__(_coconut_partial(_tick, requests, Offset(tick))))  #155 (line in Coconut source)
    return pure(AnimationManager(requests, ticker))  #156 (line in Coconut source)



@do  #159 (line in Coconut source)
@_coconut_lazy_annotated  #160 (line in Coconut source)
async def _tick(requests: TChan[_Request], every: Offset, target: Time) -> IO[Unit]:  #160 (line in Coconut source)
    now = await getTime  #161 (line in Coconut source)
    await atomically(writeTChan(requests, _Tick(now)))  #162 (line in Coconut source)
    following = addOffset(every, target)  #163 (line in Coconut source)
    await threadDelay(max(0, subtractTime(following, now).milliseconds) * 1000)  #164 (line in Coconut source)
    return _tick(requests, every, following)  #165 (line in Coconut source)



if TYPE_CHECKING:  #168 (line in Coconut source)
    _Send = _coconut.TypeAliasType("_Send", '_coconut.typing.Callable[[EventM[T.Any, T.Any, Unit]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    _Send = _coconut_type_alias('_Send', '_coconut.typing.Callable[[EventM[T.Any, T.Any, Unit]], IO[Unit]]', _coconut.globals())  #168 (line in Coconut source)



@do  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
async def _manage(  #172 (line in Coconut source)
    requests: TChan[_Request],  #173 (line in Coconut source)
    send: _Send,  #174 (line in Coconut source)
    next_id: int,  #175 (line in Coconut source)
    running: T.Tuple[_Running, ...]  #176 (line in Coconut source)
    ) -> IO[Unit]:  #177 (line in Coconut source)
    _coconut_case_match_to_1 = await atomically(readTChan(requests))  #178 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #179 (line in Coconut source)
    if TYPE_CHECKING:  #179 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #179 (line in Coconut source)
        _coconut_match_set_name_clip = _coconut.unmatched  #179 (line in Coconut source)
        _coconut_match_set_name_milliseconds = _coconut.unmatched  #179 (line in Coconut source)
        _coconut_match_set_name_mode = _coconut.unmatched  #179 (line in Coconut source)
        _coconut_match_set_name_part = _coconut.unmatched  #179 (line in Coconut source)
        clip = _coconut.unmatched  #179 (line in Coconut source)
        milliseconds = _coconut.unmatched  #179 (line in Coconut source)
        mode = _coconut.unmatched  #179 (line in Coconut source)
        part = _coconut.unmatched  #179 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Start):  #179 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Start and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _Start, '_Start', 4)  #179 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #179 (line in Coconut source)
            _coconut_match_set_name_clip = _coconut_match_temp_5[0]  #179 (line in Coconut source)
            _coconut_match_set_name_milliseconds = _coconut_match_temp_5[1]  #179 (line in Coconut source)
            _coconut_match_set_name_mode = _coconut_match_temp_5[2]  #179 (line in Coconut source)
            _coconut_match_set_name_part = _coconut_match_temp_5[3]  #179 (line in Coconut source)
            _coconut_case_match_check_1 = True  #179 (line in Coconut source)
    if _coconut_case_match_check_1:  #179 (line in Coconut source)
        clip = _coconut_match_set_name_clip  #179 (line in Coconut source)
        milliseconds = _coconut_match_set_name_milliseconds  #179 (line in Coconut source)
        mode = _coconut_match_set_name_mode  #179 (line in Coconut source)
        part = _coconut_match_set_name_part  #179 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #179 (line in Coconut source)
        started = await getTime  #180 (line in Coconut source)
        await send(assign(part, Just(Animation(0, next_id, clip))))  #181 (line in Coconut source)
        return _manage(requests, send, next_id + 1, running + (_Running(  #182 (line in Coconut source)
            next_id,  #183 (line in Coconut source)
            clipLength(clip),  #184 (line in Coconut source)
            0,  #185 (line in Coconut source)
            milliseconds,  #186 (line in Coconut source)
            mode,  #187 (line in Coconut source)
            part,  #188 (line in Coconut source)
            addOffset(Offset(milliseconds), started)),))  #189 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #191 (line in Coconut source)
            _coconut_match_set_name_number = _coconut.unmatched  #191 (line in Coconut source)
            number = _coconut.unmatched  #191 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Stop):  #191 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Stop and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Stop, '_Stop', 1)  #191 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #191 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_temp_6[0]  #191 (line in Coconut source)
                _coconut_case_match_check_1 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_1:  #191 (line in Coconut source)
            number = _coconut_match_set_name_number  #191 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #191 (line in Coconut source)
            await sequence_([send(_cleared(a)) for a in running if a.id == number])  #192 (line in Coconut source)
            return _manage(  #193 (line in Coconut source)
                requests, send, next_id, tuple((a for a in running if a.id != number)))  #194 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #196 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Shutdown):  #196 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Shutdown and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Shutdown, '_Shutdown', 0)  #196 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #196 (line in Coconut source)
                _coconut_case_match_check_1 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
            return send(sequence_(map(_cleared, running))) if running else pure(())  #197 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
            _coconut_match_set_name_now = _coconut.unmatched  #198 (line in Coconut source)
            now = _coconut.unmatched  #198 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Tick):  #198 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Tick and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Tick, '_Tick', 1)  #198 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #198 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_8[0]  #198 (line in Coconut source)
                _coconut_case_match_check_1 = True  #198 (line in Coconut source)
        if _coconut_case_match_check_1:  #198 (line in Coconut source)
            now = _coconut_match_set_name_now  #198 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #198 (line in Coconut source)
            finished = [  #199 (line in Coconut source)
                a  #200 (line in Coconut source)
                for a in running  #201 (line in Coconut source)
                if a.mode == Once() and a.frame == a.frames - 1 and a.next_time <= now]  #202 (line in Coconut source)
            going_on = [a for a in running if a not in finished]  #204 (line in Coconut source)
            due = [a for a in going_on if a.next_time <= now]  #205 (line in Coconut source)
            after = tuple((_advanced(now, a) if a in due else a for a in going_on))  #206 (line in Coconut source)
            changes = list(map(_cleared, finished)) + [  #207 (line in Coconut source)
                _shown(a) for a in after if a.id in [x.id for x in due]]  #208 (line in Coconut source)
            if changes:  #210 (line in Coconut source)
                await send(sequence_(changes))  #211 (line in Coconut source)
            return _manage(requests, send, next_id, after)  #212 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #178 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Start) or _coconut.isinstance(_coconut_case_match_to_1, _Stop) or _coconut.isinstance(_coconut_case_match_to_1, _Shutdown) or _coconut.isinstance(_coconut_case_match_to_1, _Tick):  #178 (line in Coconut source)
                _coconut.match_already_handled()  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #178 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #178 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _cleared(a: _Running) -> EventM[T.Any, T.Any, Unit]:  #215 (line in Coconut source)
    return _coconut_tail_call_of(assign)(a.where_, nothing)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleared)  #215 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _shown(a: _Running) -> EventM[T.Any, T.Any, Unit]:  #218 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(_coconut_forward_compose(_Just, a.where_), _coconut.operator.methodcaller("_replace", animationFrameIndex=a.frame))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #218 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _advanced(now: Time, a: _Running) -> _Running:  #222 (line in Coconut source)
    """By as many frames as it has been long enough for."""  #223 (line in Coconut source)
    steps = 1 + subtractTime(now, a.next_time).milliseconds // a.milliseconds  #224 (line in Coconut source)
    frame = (  #225 (line in Coconut source)
        (a.frame + steps) % a.frames  #226 (line in Coconut source)
        if a.mode == Loop()  #227 (line in Coconut source)
        else min(a.frame + steps, a.frames - 1))  #228 (line in Coconut source)
    return _coconut_tail_call_of(a._replace)(  #230 (line in Coconut source)
        frame=frame, next_time=addOffset(Offset(steps * a.milliseconds), a.next_time))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advanced)  #222 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _ask(manager: AnimationManager[T.Any, T.Any, T.Any], request: _Request) -> T.Any:  #235 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(atomically(writeTChan(manager.requests, request)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #235 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #239 (line in Coconut source)
_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def startAnimation(  #239 (line in Coconut source)
    manager: AnimationManager[_coconut_typevar_S_8, T.Any, _coconut_typevar_N_9],  #240 (line in Coconut source)
    clip: Clip[_coconut_typevar_S_8, _coconut_typevar_N_9],  #241 (line in Coconut source)
    milliseconds: int,  #242 (line in Coconut source)
    mode: RunMode,  #243 (line in Coconut source)
    where_: Traversal  #244 (line in Coconut source)
    ) -> EventM[_coconut_typevar_N_9, _coconut_typevar_S_8, Unit]:  #245 (line in Coconut source)
    """
    startAnimation :: MonadIO m => AnimationManager s e n -> Clip s n -> Integer -> RunMode ->
        Traversal' s (Maybe (Animation s n)) -> m ()
    -- with how long each frame is, and which part of the state says if it's running
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(manager, _Start(clip, milliseconds, mode, where_))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startAnimation)  #239 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #254 (line in Coconut source)
_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def stopAnimation(  #254 (line in Coconut source)
    manager: AnimationManager[_coconut_typevar_S_9, T.Any, _coconut_typevar_N_10],  #255 (line in Coconut source)
    animation: Animation[_coconut_typevar_S_9, _coconut_typevar_N_10]  #256 (line in Coconut source)
    ) -> EventM[_coconut_typevar_N_10, _coconut_typevar_S_9, Unit]:  #257 (line in Coconut source)
    """stopAnimation :: MonadIO m => AnimationManager s e n -> Animation s n -> m ()"""  #258 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(manager, _Stop(animation.id))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopAnimation)  #254 (line in Coconut source)


@do  #262 (line in Coconut source)
@_coconut_lazy_annotated  #263 (line in Coconut source)
async def stopAnimationManager(  #263 (line in Coconut source)
    manager: AnimationManager[T.Any, T.Any, T.Any]  #264 (line in Coconut source)
    ) -> IO[Unit]:  #265 (line in Coconut source)
    """stopAnimationManager :: MonadIO m => AnimationManager s e n -> m () -- and every animation"""  #266 (line in Coconut source)
    await killThread(manager.ticker)  #267 (line in Coconut source)
    return _ask(manager, _Shutdown())  #268 (line in Coconut source)



__all__ = [  #271 (line in Coconut source)
    "Clip",  #272 (line in Coconut source)
    "newClip",  #273 (line in Coconut source)
    "newClip_",  #274 (line in Coconut source)
    "clipLength",  #275 (line in Coconut source)
    "pingPongClip",  #276 (line in Coconut source)
    "reverseClip",  #277 (line in Coconut source)
    "RunMode",  #278 (line in Coconut source)
    "Animation",  #279 (line in Coconut source)
    "renderAnimation",  #280 (line in Coconut source)
    "AnimationManager",  #281 (line in Coconut source)
    "minTickTime",  #282 (line in Coconut source)
    "startAnimationManager",  #283 (line in Coconut source)
    "startAnimation",  #284 (line in Coconut source)
    "stopAnimation",  #285 (line in Coconut source)
    "stopAnimationManager",  #286 (line in Coconut source)
    "Once",  #287 (line in Coconut source)
    "Loop"]  #288 (line in Coconut source)
