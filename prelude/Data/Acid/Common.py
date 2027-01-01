#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8cb3a69

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Acid/Common.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Acid.Common: Update and Query, and the events that are made of them.

acidEvent takes the place of Haskell's makeAcidic. The action that a decorated
function returns remembers which function that was, and its arguments, so
`update` can write those down.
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



import functools as _functools  #9 (line in Coconut source)
import inspect as _inspect  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #14 (line in Coconut source)
from prelude.Control.Monad.Reader import Reader  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #15 (line in Coconut source)
from prelude.Control.Monad.State import State  #16 (line in Coconut source)
from prelude.Control.Monad.State import runState  #16 (line in Coconut source)
from prelude.Control.Monad.State import state  #16 (line in Coconut source)
from prelude.Data.SafeCopy import safeGet  #17 (line in Coconut source)
from prelude.Data.SafeCopy import safePut  #17 (line in Coconut source)
from prelude.Data.Serialize import Get  #18 (line in Coconut source)
from prelude.Data.Serialize import runGet  #18 (line in Coconut source)
from prelude.Data.Serialize import runPut  #18 (line in Coconut source)
from prelude.Data.Binary import _put_all  #19 (line in Coconut source)
from prelude.util import type_parts  #20 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Serialiser(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], bytes]', '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('serialiserEncode', 'serialiserDecode')  #23 (line in Coconut source)
        def __new__(cls,  #23 (line in Coconut source)
            serialiserEncode: '_coconut.typing.Callable[[_coconut_typevar_A_0], bytes]',  #24 (line in Coconut source)
            serialiserDecode: '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_0]]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def serialiserEncode(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], bytes]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def serialiserDecode(self) -> '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_0]]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Serialiser(_coconut.NamedTuple("Serialiser", [("serialiserEncode", '_coconut.typing.Callable[[_coconut_typevar_A_0], bytes]'), ("serialiserDecode", '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Serialiser(_coconut_data_fields_Serialiser[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data Serialiser a = Serialiser
        { serialiserEncode :: a -> Lazy.ByteString
        , serialiserDecode :: Lazy.ByteString -> Either String a
        }
    """  #32 (line in Coconut source)


    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('serialiserEncode', 'serialiserDecode')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        serialiserEncode: _coconut.typing.Callable[[_coconut_typevar_A_0], bytes]  #23 (line in Coconut source)
        serialiserDecode: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_0]]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serialiserEncode, serialiserDecode,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serialiserEncode', 'serialiserDecode'))  #23 (line in Coconut source)

def safeCopySerialiser(tp: T.Any) -> Serialiser[T.Any]:  #35 (line in Coconut source)
    """
    safeCopySerialiser :: SafeCopy a => Serialiser a
    """  #38 (line in Coconut source)
    return Serialiser(_coconut_base_compose(_coconut_complex_partial(safePut, {1: tp}, 2, ()), (runPut, 0, False)), _coconut_partial(runGet, safeGet(tp)))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeCopySerialiser)  #35 (line in Coconut source)


class MethodSerialiser(_coconut.NamedTuple("MethodSerialiser", [("methodSerialiser", 'Serialiser[T.Tuple[T.Any, ...]]'), ("resultSerialiser", 'Serialiser[T.Any]')])):  #42 (line in Coconut source)
    """
    data MethodSerialiser method = MethodSerialiser
        { methodSerialiser :: Serialiser method
        , resultSerialiser :: Serialiser (MethodResult method)
        }
    -- where a method is a tuple of the arguments of an event
    """  #52 (line in Coconut source)


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('methodSerialiser', 'resultSerialiser')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        methodSerialiser: Serialiser[T.Tuple[T.Any, ...]]  #42 (line in Coconut source)
        resultSerialiser: Serialiser[T.Any]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (methodSerialiser, resultSerialiser,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('methodSerialiser', 'resultSerialiser'))  #42 (line in Coconut source)

def _get_args(tps: _coconut.typing.Sequence[T.Any]) -> Get[T.Tuple[T.Any, ...]]:  #55 (line in Coconut source)
    return reduce(  #56 (line in Coconut source)
        lambda got, tp: got.__bind__(  #57 (line in Coconut source)
            lambda xs: safeGet(tp).__fmap__(lambda x: (*xs, x))),  #58 (line in Coconut source)
        tps,  #60 (line in Coconut source)
        T.cast(Get[T.Tuple[T.Any, ...]], Get.__pure__(())))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_args)  #55 (line in Coconut source)


def _args_serialiser(tps: _coconut.typing.Sequence[T.Any]) -> Serialiser[T.Tuple[T.Any, ...]]:  #65 (line in Coconut source)
    return Serialiser(  #65 (line in Coconut source)
        lambda xs: _VERSION + runPut(_put_all(map(safePut, xs, tps))),  #66 (line in Coconut source)
        lambda bs: runGet(_get_args(tps), bs[len(_VERSION):])  #67 (line in Coconut source)
        if bs.startswith(_VERSION)  #68 (line in Coconut source)
        else Left("not the arguments of an event"))  #69 (line in Coconut source)


#: of the type of an event, which is always 0
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_args_serialiser)  #65 (line in Coconut source)


_VERSION = bytes(4)  #74 (line in Coconut source)


def safeCopyMethodSerialiser(arguments: _coconut.typing.Sequence[T.Any], result: T.Any) -> MethodSerialiser:  #77 (line in Coconut source)
    """
    safeCopyMethodSerialiser :: (SafeCopy method, SafeCopy (MethodResult method)) => MethodSerialiser method
    -- given the types of the event's arguments, and of its result
    """  #81 (line in Coconut source)
    return MethodSerialiser(_args_serialiser(arguments), safeCopySerialiser(result))  #82 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeCopyMethodSerialiser)  #77 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    Tag = _coconut.TypeAliasType("Tag", 'str')  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    Tag = _coconut_type_alias('Tag', 'str', _coconut.globals())  #88 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    Tagged = _coconut.TypeAliasType("Tagged", '(_coconut.typing.Tuple[Tag, bytes])')  # type: _coconut.typing.TypeAlias  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    Tagged = _coconut_type_alias('Tagged', '(_coconut.typing.Tuple[Tag, bytes])', _coconut.globals())  #90 (line in Coconut source)



class Method(_coconut.NamedTuple("Method", [("tag", 'Tag'), ("func", '_coconut.typing.Callable[..., T.Any]'), ("stateType", 'T.Any'), ("isUpdate", 'bool'), ("serialiser", 'MethodSerialiser')])):  #93 (line in Coconut source)
    """
    data Event st
        = UpdateEvent (ev -> Update st (EventResult ev)) (MethodSerialiser ev)
        | QueryEvent (ev -> Query st (EventResult ev)) (MethodSerialiser ev)
    -- a function that acidEvent decorates, as a log knows it
    """  #105 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('tag', 'func', 'stateType', 'isUpdate', 'serialiser')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        tag: Tag  #93 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any]  #93 (line in Coconut source)
        stateType: T.Any  #93 (line in Coconut source)
        isUpdate: bool  #93 (line in Coconut source)
        serialiser: MethodSerialiser  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, func, stateType, isUpdate, serialiser,) = _coconut.data_field_getters(5)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

    def __repr__(self) -> str:  #106 (line in Coconut source)
        return f"<Method {self.tag}>"  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'func', 'stateType', 'isUpdate', 'serialiser'))  #106 (line in Coconut source)

class Event(_coconut.NamedTuple("Event", [("method", 'Method'), ("arguments", 'T.Tuple[T.Any, ...]')])):  #109 (line in Coconut source)
    """One use of a Method."""  #110 (line in Coconut source)

    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('method', 'arguments')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        method: Method  #109 (line in Coconut source)
        arguments: T.Tuple[T.Any, ...]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, arguments,) = _coconut.data_field_getters(2)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

    def encoded(self) -> Tagged:  #112 (line in Coconut source)
        return (self.method.tag,  #113 (line in Coconut source)
            self.method.serialiser.methodSerialiser.serialiserEncode(self.arguments))  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'arguments'))  #112 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #118 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.typing.Tuple['State[_coconut_typevar_S_0, _coconut_typevar_A_1]', '_coconut.typing.Optional[Event]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #118 (line in Coconut source)
        __match_args__ = ('unUpdate', 'event')  #118 (line in Coconut source)
        def __new__(cls, unUpdate: 'State[_coconut_typevar_S_0, _coconut_typevar_A_1]', event: '_coconut.typing.Optional[Event]'):  #118 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def unUpdate(self) -> 'State[_coconut_typevar_S_0, _coconut_typevar_A_1]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def event(self) -> '_coconut.typing.Optional[Event]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    class _coconut_data_fields_Update(_coconut.NamedTuple("Update", [("unUpdate", 'State[_coconut_typevar_S_0, _coconut_typevar_A_1]'), ("event", '_coconut.typing.Optional[Event]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #118 (line in Coconut source)
        __slots__ = ()  #118 (line in Coconut source)
class Update(_coconut_data_fields_Update[_coconut_typevar_S_0, _coconut_typevar_A_1], MonadNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #118 (line in Coconut source)
    """
    newtype Update st a
    -- something that can look at the state and change it, with get, put, and
    --  modify. It can't do any IO, because it's done again when the state is
    --  opened, and has to do the same then.
    """  #124 (line in Coconut source)


    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('unUpdate', 'event')  #118 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        unUpdate: State[_coconut_typevar_S_0, _coconut_typevar_A_1]  #118 (line in Coconut source)
        event: _coconut.typing.Optional[Event]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unUpdate, event,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #118 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #118 (line in Coconut source)
        __iter_getitem__ = None  #118 (line in Coconut source)
    def __new__(cls, unUpdate: State[_coconut_typevar_S_0, _coconut_typevar_A_1], event: _coconut.typing.Optional[Event]=None):  #118 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unUpdate, event))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #118 (line in Coconut source)
        _field_defaults = {"event": __new__.__defaults__[0]}  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unUpdate', 'event'))  #118 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #127 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    class _coconut_data_fields_Query(_coconut.typing.Tuple['Reader[_coconut_typevar_S_1, _coconut_typevar_A_2]', '_coconut.typing.Optional[Event]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #127 (line in Coconut source)
        __match_args__ = ('unQuery', 'event')  #127 (line in Coconut source)
        def __new__(cls, unQuery: 'Reader[_coconut_typevar_S_1, _coconut_typevar_A_2]', event: '_coconut.typing.Optional[Event]'):  #127 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def unQuery(self) -> 'Reader[_coconut_typevar_S_1, _coconut_typevar_A_2]':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def event(self) -> '_coconut.typing.Optional[Event]':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    class _coconut_data_fields_Query(_coconut.NamedTuple("Query", [("unQuery", 'Reader[_coconut_typevar_S_1, _coconut_typevar_A_2]'), ("event", '_coconut.typing.Optional[Event]')]), _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #127 (line in Coconut source)
        __slots__ = ()  #127 (line in Coconut source)
class Query(_coconut_data_fields_Query[_coconut_typevar_S_1, _coconut_typevar_A_2], MonadNewtype[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #127 (line in Coconut source)
    """
    newtype Query st a
    -- something that can only look at the state, with ask and asks
    """  #131 (line in Coconut source)


    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('unQuery', 'event')  #127 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        unQuery: Reader[_coconut_typevar_S_1, _coconut_typevar_A_2]  #127 (line in Coconut source)
        event: _coconut.typing.Optional[Event]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unQuery, event,) = _coconut.data_field_getters(2)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #127 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #127 (line in Coconut source)
        __iter_getitem__ = None  #127 (line in Coconut source)
    def __new__(cls, unQuery: Reader[_coconut_typevar_S_1, _coconut_typevar_A_2], event: _coconut.typing.Optional[Event]=None):  #127 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unQuery, event))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #127 (line in Coconut source)
        _field_defaults = {"event": __new__.__defaults__[0]}  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unQuery', 'event'))  #127 (line in Coconut source)

_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def runUpdate(m: Update[_coconut_typevar_S_2, _coconut_typevar_A_3], s: _coconut_typevar_S_2) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_S_2]):  #134 (line in Coconut source)
    """
    runUpdate :: Update s r -> s -> (r, s)
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(runState)(Update.resolve(m).unwrap(), s)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runUpdate)  #134 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def runQuery(m: Query[_coconut_typevar_S_3, _coconut_typevar_A_4], s: _coconut_typevar_S_3) -> _coconut_typevar_A_4:  #141 (line in Coconut source)
    """
    runQuery :: Query s r -> s -> r
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(runReader)(Query.resolve(m).unwrap(), s)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runQuery)  #141 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #148 (line in Coconut source)

def liftQuery(m: Query[_coconut_typevar_S_4, _coconut_typevar_A_5]) -> Update[_coconut_typevar_S_4, _coconut_typevar_A_5]:  #148 (line in Coconut source)
    """
    liftQuery :: Query st a -> Update st a
    -- does a query as part of an update
    """  #152 (line in Coconut source)
    return Update(state(lambda s: (runQuery(m, s), s)))  #153 (line in Coconut source)


#: the events of all types of states, by their tags
if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftQuery)  #148 (line in Coconut source)


_methods: T.Dict[Tag, Method] = {}  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)


def _kind_of(returns: T.Any) -> T.Any:  #160 (line in Coconut source)
    origin, _ = type_parts(returns)  #161 (line in Coconut source)
    if origin not in (Update, Query):  #162 (line in Coconut source)
        raise TypeError(  #163 (line in Coconut source)
            f"an acid event has to be annotated as an Update or a Query of some state, not {returns!r}")  #164 (line in Coconut source)
    return origin  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind_of)  #160 (line in Coconut source)


def _method(tag: Tag, func: _coconut.typing.Callable[..., T.Any]) -> Method:  #169 (line in Coconut source)
    _coconut_where_hints_0 = T.get_type_hints(func, include_extras=True)  #180 (line in Coconut source)
    _coconut_where_kind_0 = _kind_of(_coconut_where_hints_0.get("return"))  #181 (line in Coconut source)
    _coconut_where_state_type_0, _coconut_where_result_type_0 = type_parts(_coconut_where_hints_0["return"])[1]  #182 (line in Coconut source)


    return Method(  #170 (line in Coconut source)
        tag,  #171 (line in Coconut source)
        func,  #172 (line in Coconut source)
        _coconut_where_state_type_0, _coconut_where_kind_0 is Update,  #174 (line in Coconut source)
        safeCopyMethodSerialiser(  #175 (line in Coconut source)
            [_coconut_where_hints_0.get(name, T.Any) for name in _inspect.signature(func).parameters], _coconut_where_result_type_0))  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method)  #169 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", bound='_coconut.typing.Callable[..., T.Any]', infer_variance=True)  #185 (line in Coconut source)

def acidEventAs(tag: str) -> _coconut.typing.Callable[[_coconut_typevar_F_0], _coconut_typevar_F_0]:  #185 (line in Coconut source)
    """
    acidEvent for an event that's called something else in the log, such as
    what it was called before it was renamed, or by a Haskell program
    ("Main.InsertKey").
    """  #190 (line in Coconut source)
    return _coconut_partial(_acid_event, tag)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acidEventAs)  #185 (line in Coconut source)


_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", bound='_coconut.typing.Callable[..., T.Any]', infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def acidEvent(func: _coconut_typevar_F_1) -> _coconut_typevar_F_1:  #194 (line in Coconut source)
    """
    makeAcidic :: Name -> [Name] -> Q [Dec]
    -- a decorator for the functions that update and query do. What's written
    --  to the log is the function's name and arguments, so each needs a type
    --  that Data.SafeCopy knows, as the result does if the state is remote:

        @acidEvent
        @do
        async def insertKey(key: str, value: str) -> Update[KeyValue, Unit]:
            KeyValue(store) = await get
            return put(KeyValue(fd{**store, key: value}))

        update(acid, insertKey("a", "b"))

    -- An event that's in a log has to stay as it was until there's a
    --  checkpoint after it, and an archive of what's before that: its name,
    --  its arguments (or a migration of their types), and what it does.
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_acid_event)(f"{func.__module__}.{func.__qualname__}", func)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acidEvent)  #194 (line in Coconut source)


def _acid_event(tag: Tag, func: T.Any) -> T.Any:  #216 (line in Coconut source)
    made = _method(tag, func)  #217 (line in Coconut source)
    signature = _inspect.signature(func)  #218 (line in Coconut source)
    kind: T.Any = Update if made.isUpdate else Query  #219 (line in Coconut source)
    _methods[tag] = made  # NOQA (events are looked up by their names)  #220 (line in Coconut source)

    @_functools.wraps(func)  #222 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #223 (line in Coconut source)
    def event(*args: T.Any, **kwargs: T.Any) -> T.Any:  #223 (line in Coconut source)
        bound = signature.bind(*args, **kwargs)  #224 (line in Coconut source)
        bound.apply_defaults()  #225 (line in Coconut source)
        action = func(*bound.args)  #226 (line in Coconut source)
        return _coconut_tail_call_of(kind)(_action_of(kind, action), Event(made, bound.args))  #227 (line in Coconut source)


    return event  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acid_event)  #216 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _action_of(kind: T.Any, action: T.Any) -> T.Any:  #232 (line in Coconut source)
    """What's inside of an Update or a Query, which can also be a plain State's or Reader's action."""  #233 (line in Coconut source)
    return _coconut_tail_call_of((action if (isinstance)(action, kind) else kind.over(action)).unwrap)()  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_action_of)  #232 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    MethodMap = _coconut.TypeAliasType("MethodMap", 'T.Dict[Tag, Method]')  # type: _coconut.typing.TypeAlias  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    MethodMap = _coconut_type_alias('MethodMap', 'T.Dict[Tag, Method]', _coconut.globals())  #237 (line in Coconut source)



def acidEvents(initial: T.Any) -> MethodMap:  #240 (line in Coconut source)
    """
    acidEvents :: IsAcidic st => [Event st]
    -- the events of a state's type, given a state, by their tags
    """  #244 (line in Coconut source)
    return {  #245 (line in Coconut source)
        tag: made  #246 (line in Coconut source)
        for tag, made in _methods.items()  #247 (line in Coconut source)
        if (isinstance)(initial, type_parts(made.stateType)[0])}  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acidEvents)  #240 (line in Coconut source)


def _event_of(m: T.Any, kind: T.Any) -> Event:  #252 (line in Coconut source)
    event = m.event if (isinstance)(m, kind) else None  #253 (line in Coconut source)
    if event is None:  #254 (line in Coconut source)
        raise TypeError(  #255 (line in Coconut source)
            f"only what a function that's decorated with acidEvent returns can be done to an AcidState, not {m!r}")  #256 (line in Coconut source)
    return event  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_event_of)  #252 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _lookup(methods: MethodMap, tag: Tag) -> Method:  #261 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := methods.get(tag)) is None:  #262 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #262 (line in Coconut source)
            f"Data.Acid.Core: This method is required but not available: {tag!r}. "  #263 (line in Coconut source)
            + "Did you perhaps remove it before creating a checkpoint?")  #264 (line in Coconut source)
    return __coconut_none_coalesce_0__  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #261 (line in Coconut source)


def _step(methods: MethodMap, tagged: Tagged) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #268 (line in Coconut source)
    """What an event that comes as bytes does to a state, and its result."""  #269 (line in Coconut source)
    _coconut_where_made_0 = _lookup(methods, tagged[0])  #271 (line in Coconut source)
    _coconut_where_decode_0 = _coconut_where_made_0.serialiser.methodSerialiser.serialiserDecode  #272 (line in Coconut source)


    return _coconut_partial(_run_method, _coconut_where_made_0, _right("Data.Acid.Core", _coconut_where_decode_0(tagged[1])))  #270 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _run_method(made: Method, args: T.Tuple[T.Any, ...], s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #275 (line in Coconut source)
    if made.isUpdate:  #277 (line in Coconut source)
        return _coconut_tail_call_of(runUpdate)(made.func(*args), s)  #276 (line in Coconut source)
    return (runQuery(made.func(*args), s), s)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_method)  #275 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def _right(source: str, x: Either[str, _coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #282 (line in Coconut source)
    """What was decoded; it's an error if it couldn't be."""  #283 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda msg: error(f"{source}: {msg}"), ident, x)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #282 (line in Coconut source)


def _state_type(initial: T.Any, methods: MethodMap) -> T.Any:  #287 (line in Coconut source)
    """The type of a state, with its arguments, if it has events that say what they are."""  #288 (line in Coconut source)
    return (type(initial) if (__coconut_none_coalesce_1__ := next((made.stateType for made in methods.values()), None)) is None else __coconut_none_coalesce_1__)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state_type)  #287 (line in Coconut source)


__all__ = [  #292 (line in Coconut source)
    "Serialiser",  #293 (line in Coconut source)
    "MethodSerialiser",  #294 (line in Coconut source)
    "safeCopySerialiser",  #295 (line in Coconut source)
    "safeCopyMethodSerialiser",  #296 (line in Coconut source)
    "Tag",  #297 (line in Coconut source)
    "Tagged",  #298 (line in Coconut source)
    "Method",  #299 (line in Coconut source)
    "Event",  #300 (line in Coconut source)
    "Update",  #301 (line in Coconut source)
    "Query",  #302 (line in Coconut source)
    "runUpdate",  #303 (line in Coconut source)
    "runQuery",  #304 (line in Coconut source)
    "liftQuery",  #305 (line in Coconut source)
    "acidEvent",  #306 (line in Coconut source)
    "acidEventAs",  #307 (line in Coconut source)
    "MethodMap",  #308 (line in Coconut source)
    "acidEvents"]  #309 (line in Coconut source)
