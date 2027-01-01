#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x398f6ca5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Binary/Get.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Binary.Get: a monad for decoding binary data (the binary package).

    @do
    async def packet() -> Get[(int; bytes)]:
        kind = await getWord8
        size = await getWord16be
        payload = await getByteString(size)
        return pure((kind, payload))

    runGet(packet(), b"\\x01\\x00\\x03abc") == (1, b"abc")

runGetIncremental decodes input that arrives in pieces: it returns a
Decoder that's Partial (a function to give the next piece to) until there's
enough input. Long chains of binds run in constant stack space.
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



import struct as _struct  #18 (line in Coconut source)
import sys as _sys  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import Monadic  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.trampoline import Bind  #23 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_Get(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('action',)  #37 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Get[_coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def action(self) -> 'T.Any':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Get(_coconut.NamedTuple("Get", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class Get(_coconut_data_fields_Get[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
    """
    data Get a
    -- a decoder; as an Alternative, x `alt` y runs y from where x started
    --  if x fails
    """  #42 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('action',)  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        action: T.Any  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #37 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #37 (line in Coconut source)
        __iter_getitem__ = None  #37 (line in Coconut source)

    @staticmethod  #43 (line in Coconut source)
    def __pure__(x: T.Any) -> Get[T.Any]:  #44 (line in Coconut source)
        return Get(_Return(x))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __fmap__(self,  #46 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Get[_coconut_typevar_B_0]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #46 (line in Coconut source)
            lambda x: Get(_Return(func(x))))  #47 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Get[_coconut_typevar_B_1]]) -> Get[_coconut_typevar_B_1]:  #50 (line in Coconut source)
        return Get(Bind(self, func))  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    def __fail__(msg: str) -> Get[T.Any]:  #53 (line in Coconut source)
        return Get(_Fail(msg))  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __empty__() -> Get[T.Any]:  #56 (line in Coconut source)
        return Get(_Fail("Data.Binary.Get(Alternative).empty"))  #56 (line in Coconut source)


    def __alt__(self, other: Get[_coconut_typevar_B_2]) -> Get[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #58 (line in Coconut source)
        return Get(_Alt(self, other))  #58 (line in Coconut source)


    def __repr__(self) -> str:  #60 (line in Coconut source)
        return "<Get>"  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #60 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def asGet(m: T.Any) -> Get[T.Any]:  #63 (line in Coconut source)
    """
    asGet :: Get a -> Get a
    -- resolves placeholders like pure(x) to Get
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullGet)  #68 (line in Coconut source)


#: how many bytes had been read when something happened
if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGet)  #63 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    ByteOffset = _coconut.TypeAliasType("ByteOffset", 'int')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    ByteOffset = _coconut_type_alias('ByteOffset', 'int', _coconut.globals())  #72 (line in Coconut source)



class _coconut_union_Decoder(_coconut.union_base):  #75 (line in Coconut source)
    """
    data Decoder a = Fail ByteString ByteOffset String
                   | Partial (Maybe ByteString -> Decoder a)
                   | Done ByteString ByteOffset a
    -- the state of a decoder: finished, with the input it didn't use, or
    --  waiting for the next piece of input (Nothing if there isn't any)
    """  #82 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Fail], _coconut.typing.Type[Partial], _coconut.typing.Type[Done]], ...]]'  #75 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Decoder]]'  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        _coconut_union_variants = ('Fail', 'Partial', 'Done')  #75 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Decoder = _coconut.class_named(_coconut_py_str('Decoder'))(_coconut_union_Decoder)  #75 (line in Coconut source)
class Fail(_coconut_union_Decoder, _coconut.NamedTuple("Fail", [("rest", 'bytes'), ("offset", 'int'), ("msg", 'str')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('rest', 'offset', 'msg')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        rest: bytes  #83 (line in Coconut source)
        offset: int  #83 (line in Coconut source)
        msg: str  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, offset, msg,) = _coconut.data_field_getters(3)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'offset', 'msg'))  #83 (line in Coconut source)
class Partial(_coconut_union_Decoder, _coconut.NamedTuple("Partial", [("resume", '_coconut.typing.Callable[[Maybe[bytes]], T.Any]')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('resume',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        resume: _coconut.typing.Callable[[Maybe[bytes]], T.Any]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #84 (line in Coconut source)
class Done(_coconut_union_Decoder, _coconut.NamedTuple("Done", [("rest", 'bytes'), ("offset", 'int'), ("value", 'T.Any')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('rest', 'offset', 'value')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        rest: bytes  #85 (line in Coconut source)
        offset: int  #85 (line in Coconut source)
        value: T.Any  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, offset, value,) = _coconut.data_field_getters(3)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'offset', 'value'))  #85 (line in Coconut source)


# What a Get can hold (besides a Bind), for _run to interpret:


if TYPE_CHECKING:  #75 (line in Coconut source)
    Decoder: _coconut.typing.TypeAlias = Fail | Partial | Done  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _coconut_union_Decoder.__union_variants__ = (Fail, Partial, Done)  #75 (line in Coconut source)
    _coconut_union_Decoder.__union__ = _coconut_union_Decoder  #75 (line in Coconut source)
    Decoder = _coconut_union_Decoder  #75 (line in Coconut source)

class _Return(_coconut.collections.namedtuple("_Return", ('x',))):  #91 (line in Coconut source)
    """pure(x)."""  #92 (line in Coconut source)


    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('x',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class _Fail(_coconut.collections.namedtuple("_Fail", ('msg',))):  #95 (line in Coconut source)
    """fail(msg)."""  #96 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('msg',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

class _Read(_coconut.collections.namedtuple("_Read", ('step',))):  #99 (line in Coconut source)
    """
    Reads some input: step(buf, start, end, done) returns Right((result, new
    start)), Left(an error message), or None if it needs more than what's in
    buf[start:end] (which is an error if done, when there won't be more).
    """  #104 (line in Coconut source)


    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('step',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)

class _BytesRead(_coconut.collections.namedtuple("_BytesRead", ())):  #107 (line in Coconut source)
    """bytesRead."""  #108 (line in Coconut source)


    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class _Alt(_coconut.collections.namedtuple("_Alt", ('first', 'second'))):  #111 (line in Coconut source)
    """first `alt` second."""  #112 (line in Coconut source)


    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('first', 'second')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class _LookAhead(_coconut.collections.namedtuple("_LookAhead", ('m', 'keep'))):  #115 (line in Coconut source)
    """Runs m, and goes back to where it started unless keep(m's result)."""  #116 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('m', 'keep')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, keep,) = _coconut.data_field_getters(2)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

class _Isolate(_coconut.collections.namedtuple("_Isolate", ('n', 'm'))):  #119 (line in Coconut source)
    """Runs m on exactly the next n bytes."""  #120 (line in Coconut source)


    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('n', 'm')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n, m,) = _coconut.data_field_getters(2)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)

class _Label(_coconut.collections.namedtuple("_Label", ('name', 'm'))):  #123 (line in Coconut source)
    """Adds name to m's error messages."""  #124 (line in Coconut source)


    # The interpreter. The input is a buffer and the position that it starts at;
    #  all other positions are absolute. A window is the position that bytesRead
    #  counts from and the one that input can be read up to (None if there's no
    #  limit), which isolate changes. The frames are what's left to do, as a
    #  linked list, (frame, rest) or (): a function from a Bind, or one of the
    #  data types below.


    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('name', 'm')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, m,) = _coconut.data_field_getters(2)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

class _Input(_coconut.collections.namedtuple("_Input", ('buf', 'base', 'done'))):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('buf', 'base', 'done')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (buf, base, done,) = _coconut.data_field_getters(3)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)



class _Or(_coconut.collections.namedtuple("_Or", ('second', 'pos', 'window'))):  #138 (line in Coconut source)
    """If this fails, runs second from pos."""  #139 (line in Coconut source)


    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('second', 'pos', 'window')  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (second, pos, window,) = _coconut.data_field_getters(3)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)

class _Back(_coconut.collections.namedtuple("_Back", ('pos', 'keep'))):  #142 (line in Coconut source)
    """Goes back to pos unless keep(the result)."""  #143 (line in Coconut source)


    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('pos', 'keep')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos, keep,) = _coconut.data_field_getters(2)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)

class _EndIsolate(_coconut.collections.namedtuple("_EndIsolate", ('window',))):  #146 (line in Coconut source)
    """Checks that everything in the window was read, and goes back to the one outside it."""  #147 (line in Coconut source)


    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('window',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (window,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)

class _Named(_coconut.collections.namedtuple("_Named", ('name',))):  #150 (line in Coconut source)
    """Adds name to an error message."""  #151 (line in Coconut source)


    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('name',)  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def _run(m: Get[T.Any], inp: _Input, pos: int, window: T.Any, frames: T.Any) -> Decoder:  #154 (line in Coconut source)
    while True:  #154 (line in Coconut source)
        _coconut_case_match_to_0 = m.action  #155 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #156 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #156 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #156 (line in Coconut source)
            inner = _coconut.unmatched  #156 (line in Coconut source)
            func = _coconut.unmatched  #156 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #156 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #156 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #156 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #156 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0[1]  #156 (line in Coconut source)
                _coconut_case_match_check_0 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_0:  #156 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #156 (line in Coconut source)
            func = _coconut_match_set_name_func  #156 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
            try:  #157 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #157 (line in Coconut source)
            except _coconut.NameError:  #157 (line in Coconut source)
                _coconut_tre_check_0 = False  #157 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #157 (line in Coconut source)
                (m, inp, pos, window, frames,) = (asGet(inner), inp, pos, window, (func, frames),)  #157 (line in Coconut source)
                continue  #157 (line in Coconut source)
            else:  #157 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asGet(inner), inp, pos, window, (func, frames))  #157 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #158 (line in Coconut source)
                x = _coconut.unmatched  #158 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #158 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Return and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #158 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #158 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_case_match_check_0:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, inp, pos, window, frames)  #159 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut.unmatched  #160 (line in Coconut source)
                msg = _coconut.unmatched  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Fail):  #160 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Fail and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Fail, '_Fail', 1)  #160 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #160 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_2[0]  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_0:  #160 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #160 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                return _coconut_tail_call_of(_give_up)(msg, inp, pos, frames)  #161 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #162 (line in Coconut source)
                step = _coconut.unmatched  #162 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Read):  #162 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Read and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Read, '_Read', 1)  #162 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #162 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_3[0]  #162 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_case_match_check_0:  #162 (line in Coconut source)
                step = _coconut_match_set_name_step  #162 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
                return _coconut_tail_call_of(_step)(step, inp, pos, window, frames)  #163 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _BytesRead):  #164 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _BytesRead and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, _BytesRead, '_BytesRead', 0)  #164 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #164 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(pos - window[0], inp, pos, window, frames)  #165 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #166 (line in Coconut source)
                _coconut_match_set_name_second = _coconut.unmatched  #166 (line in Coconut source)
                first = _coconut.unmatched  #166 (line in Coconut source)
                second = _coconut.unmatched  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #166 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Alt and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #166 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #166 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_5[0]  #166 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_5[1]  #166 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_0:  #166 (line in Coconut source)
                first = _coconut_match_set_name_first  #166 (line in Coconut source)
                second = _coconut_match_set_name_second  #166 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
                try:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #167 (line in Coconut source)
                except _coconut.NameError:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = False  #167 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #167 (line in Coconut source)
                    (m, inp, pos, window, frames,) = (  #167 (line in Coconut source)
                        asGet(first), inp, pos, window, (_Or(second, pos, window), frames),)  #168 (line in Coconut source)
                    continue  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(  #167 (line in Coconut source)
                        asGet(first), inp, pos, window, (_Or(second, pos, window), frames))  #168 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut.unmatched  #170 (line in Coconut source)
                _coconut_match_set_name_keep = _coconut.unmatched  #170 (line in Coconut source)
                ahead = _coconut.unmatched  #170 (line in Coconut source)
                keep = _coconut.unmatched  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #170 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _LookAhead and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 2)  #170 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #170 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_6[0]  #170 (line in Coconut source)
                    _coconut_match_set_name_keep = _coconut_match_temp_6[1]  #170 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_0:  #170 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #170 (line in Coconut source)
                keep = _coconut_match_set_name_keep  #170 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #170 (line in Coconut source)
                try:  #171 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #171 (line in Coconut source)
                except _coconut.NameError:  #171 (line in Coconut source)
                    _coconut_tre_check_0 = False  #171 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #171 (line in Coconut source)
                    (m, inp, pos, window, frames,) = (asGet(ahead), inp, pos, window, (_Back(pos, keep), frames),)  #171 (line in Coconut source)
                    continue  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asGet(ahead), inp, pos, window, (_Back(pos, keep), frames))  #171 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #172 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #172 (line in Coconut source)
                _coconut_match_set_name_isolated = _coconut.unmatched  #172 (line in Coconut source)
                n = _coconut.unmatched  #172 (line in Coconut source)
                isolated = _coconut.unmatched  #172 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Isolate):  #172 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Isolate and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Isolate, '_Isolate', 2)  #172 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #172 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_7[0]  #172 (line in Coconut source)
                    _coconut_match_set_name_isolated = _coconut_match_temp_7[1]  #172 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_case_match_check_0:  #172 (line in Coconut source)
                n = _coconut_match_set_name_n  #172 (line in Coconut source)
                isolated = _coconut_match_set_name_isolated  #172 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #172 (line in Coconut source)
                end = pos + n if window[1] is None else min(pos + n, window[1])  #173 (line in Coconut source)
                try:  #174 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #174 (line in Coconut source)
                except _coconut.NameError:  #174 (line in Coconut source)
                    _coconut_tre_check_0 = False  #174 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #174 (line in Coconut source)
                    (m, inp, pos, window, frames,) = (  #174 (line in Coconut source)
                        asGet(isolated), inp, pos, (pos, end), (_EndIsolate(window), frames),)  #175 (line in Coconut source)
                    continue  #174 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(  #174 (line in Coconut source)
                        asGet(isolated), inp, pos, (pos, end), (_EndIsolate(window), frames))  #175 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #177 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #177 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut.unmatched  #177 (line in Coconut source)
                name = _coconut.unmatched  #177 (line in Coconut source)
                labelled = _coconut.unmatched  #177 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #177 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Label and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #177 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #177 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_8[0]  #177 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_8[1]  #177 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_case_match_check_0:  #177 (line in Coconut source)
                name = _coconut_match_set_name_name  #177 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #177 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
                try:  #178 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #178 (line in Coconut source)
                except _coconut.NameError:  #178 (line in Coconut source)
                    _coconut_tre_check_0 = False  #178 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #178 (line in Coconut source)
                    (m, inp, pos, window, frames,) = (asGet(labelled), inp, pos, window, (_Named(name), frames),)  #178 (line in Coconut source)
                    continue  #178 (line in Coconut source)
                else:  #178 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asGet(labelled), inp, pos, window, (_Named(name), frames))  #178 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
            raise TypeError(f"not a Get: {m!r}")  #180 (line in Coconut source)
        return None  #154 (line in Coconut source)

_coconut_recursive_func_0 = _run  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #154 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _step(step: T.Any, inp: _Input, pos: int, window: T.Any, frames: T.Any) -> Decoder:  #183 (line in Coconut source)
    have = inp.base + len(inp.buf)  #184 (line in Coconut source)
    limited = window[1] is not None and window[1] <= have  #185 (line in Coconut source)
    end = window[1] if limited else have  #186 (line in Coconut source)
    _coconut_case_match_to_1 = step(inp.buf, pos - inp.base, end - inp.base, inp.done or limited)  #187 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #188 (line in Coconut source)
    if TYPE_CHECKING:  #188 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #188 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #188 (line in Coconut source)
        _coconut_match_set_name_new_start = _coconut.unmatched  #188 (line in Coconut source)
        x = _coconut.unmatched  #188 (line in Coconut source)
        new_start = _coconut.unmatched  #188 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #188 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #188 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #188 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #188 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #188 (line in Coconut source)
                _coconut_match_set_name_new_start = _coconut_match_temp_10[1]  #188 (line in Coconut source)
                _coconut_case_match_check_1 = True  #188 (line in Coconut source)
    if _coconut_case_match_check_1:  #188 (line in Coconut source)
        x = _coconut_match_set_name_x  #188 (line in Coconut source)
        new_start = _coconut_match_set_name_new_start  #188 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #188 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, new_start))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #188 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #188 (line in Coconut source)
        return _coconut_tail_call_of(_succeed)(x, inp, inp.base + new_start, window, frames)  #189 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #190 (line in Coconut source)
        if TYPE_CHECKING:  #190 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #190 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #190 (line in Coconut source)
            msg = _coconut.unmatched  #190 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #190 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #190 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_11[0]  #190 (line in Coconut source)
                _coconut_case_match_check_1 = True  #190 (line in Coconut source)
        if _coconut_case_match_check_1:  #190 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #190 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #190 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)(msg, inp, pos, frames)  #191 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #192 (line in Coconut source)
        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #192 (line in Coconut source)
        _coconut_case_match_check_1 = True  #192 (line in Coconut source)
        if _coconut_case_match_check_1 and not (inp.done or limited):  #192 (line in Coconut source)
            _coconut_case_match_check_1 = False  #192 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                assert inp.done or limited  #192 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)("not enough bytes", inp, pos, frames)  #193 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #194 (line in Coconut source)
        return Partial(  #195 (line in Coconut source)
            _coconut_partial(_resume, step, _trimmed(inp, pos, frames), pos, window, frames))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #183 (line in Coconut source)


def _trimmed(inp: _Input, pos: int, frames: T.Any) -> _Input:  #200 (line in Coconut source)
    """Drops the input that's been read, unless something could go back to it."""  #201 (line in Coconut source)
    return inp if _goes_back(frames) else _Input(inp.buf[pos - inp.base:], pos, inp.done)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trimmed)  #200 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _goes_back(frames: T.Any) -> bool:  #205 (line in Coconut source)
    while True:  #205 (line in Coconut source)
        _coconut_case_match_to_2 = frames  #206 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #207 (line in Coconut source)
        if not TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #207 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #207 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #207 (line in Coconut source)
                _coconut_match_temp_12 = _coconut.unmatched  #207 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #207 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_2[0]  #207 (line in Coconut source)
                _coconut_case_match_check_2 = True  #207 (line in Coconut source)
            if _coconut_case_match_check_2:  #207 (line in Coconut source)
                _coconut_case_match_check_2 = False  #207 (line in Coconut source)
                if not _coconut_case_match_check_2:  #207 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, _Or):  #207 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Or and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, _Or, '_Or', 3)  #207 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #207 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #207 (line in Coconut source)

                if not _coconut_case_match_check_2:  #207 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12  #207 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _Back):  #207 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Back and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, _Back, '_Back', 2)  #207 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #207 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #207 (line in Coconut source)

            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #207 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(_, _, _) | _Back(_, _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #207 (line in Coconut source)
            return True  #208 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #209 (line in Coconut source)
                if TYPE_CHECKING:  #209 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #209 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #209 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #209 (line in Coconut source)
                    rest = _coconut.unmatched  #209 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #209 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #209 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #209 (line in Coconut source)
                if _coconut_case_match_check_2:  #209 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #209 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #209 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #209 (line in Coconut source)
                try:  #210 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_back is _coconut_recursive_func_1  #210 (line in Coconut source)
                except _coconut.NameError:  #210 (line in Coconut source)
                    _coconut_tre_check_0 = False  #210 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #210 (line in Coconut source)
                    (frames,) = (rest,)  #210 (line in Coconut source)
                    continue  #210 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_back)(rest)  #210 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #211 (line in Coconut source)
            return False  #212 (line in Coconut source)
        return None  #205 (line in Coconut source)

_coconut_recursive_func_1 = _goes_back  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_goes_back)  #205 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def _resume(step: T.Any, inp: _Input, pos: int, window: T.Any, frames: T.Any, chunk: Maybe[bytes]) -> Decoder:  #215 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #215 (line in Coconut source)
            if _coconut.isinstance(chunk, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(chunk, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #215 (line in Coconut source)
                pass  #215 (line in Coconut source)
            else:  #215 (line in Coconut source)
                _coconut.match_must_be_total(chunk)  #215 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        if _coconut.isinstance(chunk, Just):  #224 (line in Coconut source)
            more = _coconut.data_fields_tuple(_coconut.fields_of(Just)(chunk))[0]  #224 (line in Coconut source)
            return _step(step, _Input(inp.buf + more, inp.base, False), pos, window, frames)  #225 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #226 (line in Coconut source)
        if _coconut.is_instance(chunk, _coconut_case_instance_0):  #226 (line in Coconut source)
            return _step(step, _Input(inp.buf, inp.base, True), pos, window, frames)  #227 (line in Coconut source)


        raise _coconut.NotImplementedError  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    @_coconut_match_params('6 step, inp, pos, window, frames, chunk', {"step": 'T.Any', "inp": '_Input', "pos": 'int', "window": 'T.Any', "frames": 'T.Any', "chunk": 'Maybe[bytes]', "return": 'Decoder'})  #215 (line in Coconut source)
    def _resume(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("step" not in _coconut_match_kwargs) and ("inp" not in _coconut_match_kwargs) and ("pos" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs) and ("frames" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_set_name_inp = _coconut_match_args[1]  #224 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[2]  #224 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[3]  #224 (line in Coconut source)
                _coconut_match_set_name_frames = _coconut_match_args[4]  #224 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[5]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #224 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_17[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #224 (line in Coconut source)
                        _coconut_match_check_0 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, Just, 'Just', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)
                step = _coconut_match_set_name_step  #224 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #224 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #224 (line in Coconut source)
                window = _coconut_match_set_name_window  #224 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #224 (line in Coconut source)
                more = _coconut_match_set_name_more  #224 (line in Coconut source)

                return _coconut_tail_call_of(_step)(step, _Input(inp.buf + more, inp.base, False), pos, window, frames)  #225 (line in Coconut source)

        if not _coconut_match_check_0:  #226 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("step" not in _coconut_match_kwargs) and ("inp" not in _coconut_match_kwargs) and ("pos" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs) and ("frames" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_set_name_inp = _coconut_match_args[1]  #226 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[2]  #226 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[3]  #226 (line in Coconut source)
                _coconut_match_set_name_frames = _coconut_match_args[4]  #226 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[5]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #226 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_0 = True  #226 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #226 (line in Coconut source)
                        _coconut_match_check_0 = None  #226 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, Nothing, 'Nothing', 0, ())  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)
                step = _coconut_match_set_name_step  #226 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #226 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #226 (line in Coconut source)
                window = _coconut_match_set_name_window  #226 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #226 (line in Coconut source)

                return _coconut_tail_call_of(_step)(step, _Input(inp.buf, inp.base, True), pos, window, frames)  #227 (line in Coconut source)



        if not _coconut_match_check_0:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resume', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #215 (line in Coconut source)




@_coconut_tco  #230 (line in Coconut source)
def _succeed(x: T.Any, inp: _Input, pos: int, window: T.Any, frames: T.Any) -> Decoder:  #230 (line in Coconut source)
    while True:  #230 (line in Coconut source)
        _coconut_case_match_to_3 = frames  #231 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #232 (line in Coconut source)
        if not TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0)) else -1  #232 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #232 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #232 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #232 (line in Coconut source)
                _coconut_match_set_name_keep = _coconut.unmatched  #232 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #232 (line in Coconut source)
                start = _coconut.unmatched  #232 (line in Coconut source)
                keep = _coconut.unmatched  #232 (line in Coconut source)
                rest = _coconut.unmatched  #232 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #232 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_3[0]  #232 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _Back):  #232 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Back and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, _Back, '_Back', 2)  #232 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_21[0]  #232 (line in Coconut source)
                        _coconut_match_set_name_keep = _coconut_match_temp_21[1]  #232 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #232 (line in Coconut source)
            if _coconut_case_match_check_3:  #232 (line in Coconut source)
                start = _coconut_match_set_name_start  #232 (line in Coconut source)
                keep = _coconut_match_set_name_keep  #232 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #232 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #232 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Back(start, keep), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #232 (line in Coconut source)
            try:  #233 (line in Coconut source)
                _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #233 (line in Coconut source)
            except _coconut.NameError:  #233 (line in Coconut source)
                _coconut_tre_check_0 = False  #233 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #233 (line in Coconut source)
                (x, inp, pos, window, frames,) = (x, inp, pos if keep(x) else start, window, rest,)  #233 (line in Coconut source)
                continue  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, inp, pos if keep(x) else start, window, rest)  #233 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #234 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #234 (line in Coconut source)
                if TYPE_CHECKING:  #234 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #234 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #234 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #234 (line in Coconut source)
                    rest = _coconut.unmatched  #234 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #234 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_case_match_to_3[0]  #234 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #234 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, _EndIsolate):  #234 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _EndIsolate and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, _EndIsolate, '_EndIsolate', 1)  #234 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #234 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #234 (line in Coconut source)
                if _coconut_case_match_check_3:  #234 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #234 (line in Coconut source)
                if _coconut_case_match_check_3 and not (pos < window[1]):  #234 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #234 (line in Coconut source)
                    if not TYPE_CHECKING:  #234 (line in Coconut source)
                        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0)) else -1  #234 (line in Coconut source)

                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #234 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_EndIsolate(_), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #234 (line in Coconut source)
                if TYPE_CHECKING:  #234 (line in Coconut source)
                    assert pos < window[1]  #234 (line in Coconut source)
                return _coconut_tail_call_of(_give_up)(  #235 (line in Coconut source)
                    _isolate_error(pos - window[0], window[1] - window[0]), inp, pos, rest)  #236 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #238 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #238 (line in Coconut source)
                if TYPE_CHECKING:  #238 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #238 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #238 (line in Coconut source)
                    _coconut_match_set_name_outside = _coconut.unmatched  #238 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #238 (line in Coconut source)
                    outside = _coconut.unmatched  #238 (line in Coconut source)
                    rest = _coconut.unmatched  #238 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #238 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_case_match_to_3[0]  #238 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #238 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, _EndIsolate):  #238 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _EndIsolate and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, _EndIsolate, '_EndIsolate', 1)  #238 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #238 (line in Coconut source)
                            _coconut_match_set_name_outside = _coconut_match_temp_25[0]  #238 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #238 (line in Coconut source)
                if _coconut_case_match_check_3:  #238 (line in Coconut source)
                    outside = _coconut_match_set_name_outside  #238 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #238 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #238 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_EndIsolate(outside), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #238 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #238 (line in Coconut source)
                try:  #239 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #239 (line in Coconut source)
                except _coconut.NameError:  #239 (line in Coconut source)
                    _coconut_tre_check_0 = False  #239 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #239 (line in Coconut source)
                    (x, inp, pos, window, frames,) = (x, inp, pos, outside, rest,)  #239 (line in Coconut source)
                    continue  #239 (line in Coconut source)
                else:  #239 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(x, inp, pos, outside, rest)  #239 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #240 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #240 (line in Coconut source)
                if TYPE_CHECKING:  #240 (line in Coconut source)
                    rest = _coconut_sentinel  #240 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #240 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #240 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #240 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut.unmatched  #240 (line in Coconut source)
                    rest = _coconut.unmatched  #240 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #240 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_case_match_to_3[0]  #240 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #240 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #240 (line in Coconut source)
                if _coconut_case_match_check_3:  #240 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #240 (line in Coconut source)
                    if not _coconut_case_match_check_3:  #240 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_26, _Or):  #240 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Or and _coconut.len(_coconut_match_temp_26) == 3 else _coconut_match_data_fields(_coconut_match_temp_26, _Or, '_Or', 3)  #240 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #240 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #240 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #240 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26  #240 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_28, _Named):  #240 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Named and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, _Named, '_Named', 1)  #240 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #240 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #240 (line in Coconut source)

                if _coconut_case_match_check_3:  #240 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #240 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #240 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(_, _, _) | _Named(_), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #240 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #240 (line in Coconut source)
                try:  #241 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #241 (line in Coconut source)
                except _coconut.NameError:  #241 (line in Coconut source)
                    _coconut_tre_check_0 = False  #241 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #241 (line in Coconut source)
                    (x, inp, pos, window, frames,) = (x, inp, pos, window, rest,)  #241 (line in Coconut source)
                    continue  #241 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(x, inp, pos, window, rest)  #241 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #242 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #242 (line in Coconut source)
                if TYPE_CHECKING:  #242 (line in Coconut source)
                    rest = _coconut_sentinel  #242 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #242 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #242 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut.unmatched  #242 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #242 (line in Coconut source)
                    func = _coconut.unmatched  #242 (line in Coconut source)
                    rest = _coconut.unmatched  #242 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #242 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_case_match_to_3[0]  #242 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #242 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #242 (line in Coconut source)
                if _coconut_case_match_check_3:  #242 (line in Coconut source)
                    func = _coconut_match_set_name_func  #242 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #242 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #242 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (func, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #242 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #242 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asGet(func(x)), inp, pos, window, rest)  #243 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                rest = _coconut_sentinel  #244 (line in Coconut source)
            return Done(inp.buf[pos - inp.base:], pos, x)  #245 (line in Coconut source)
        return None  #230 (line in Coconut source)

_coconut_recursive_func_2 = _succeed  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #230 (line in Coconut source)


def _isolate_error(used: int, size: int) -> str:  #248 (line in Coconut source)
    return f"isolate: the decoder consumed {used} bytes which is less than the expected {size} bytes"  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isolate_error)  #248 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _give_up(msg: str, inp: _Input, pos: int, frames: T.Any) -> Decoder:  #252 (line in Coconut source)
    while True:  #252 (line in Coconut source)
        _coconut_case_match_to_4 = frames  #253 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #254 (line in Coconut source)
        if not TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_case_fact_2 = _coconut.len(_coconut_case_match_to_4) if (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0)) else -1  #254 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #254 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #254 (line in Coconut source)
                _coconut_match_set_name_second = _coconut.unmatched  #254 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #254 (line in Coconut source)
                _coconut_match_set_name_window = _coconut.unmatched  #254 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #254 (line in Coconut source)
                second = _coconut.unmatched  #254 (line in Coconut source)
                start = _coconut.unmatched  #254 (line in Coconut source)
                window = _coconut.unmatched  #254 (line in Coconut source)
                rest = _coconut.unmatched  #254 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #254 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_case_match_to_4[0]  #254 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _Or):  #254 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Or and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, _Or, '_Or', 3)  #254 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_match_temp_31[0]  #254 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_31[1]  #254 (line in Coconut source)
                        _coconut_match_set_name_window = _coconut_match_temp_31[2]  #254 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #254 (line in Coconut source)
            if _coconut_case_match_check_4:  #254 (line in Coconut source)
                second = _coconut_match_set_name_second  #254 (line in Coconut source)
                start = _coconut_match_set_name_start  #254 (line in Coconut source)
                window = _coconut_match_set_name_window  #254 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #254 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #254 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(second, start, window), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #254 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #254 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asGet(second), inp, start, window, rest)  #255 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #256 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #256 (line in Coconut source)
                if TYPE_CHECKING:  #256 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #256 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #256 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut.unmatched  #256 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #256 (line in Coconut source)
                    name = _coconut.unmatched  #256 (line in Coconut source)
                    rest = _coconut.unmatched  #256 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #256 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_case_match_to_4[0]  #256 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #256 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, _Named):  #256 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Named and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, _Named, '_Named', 1)  #256 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #256 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_33[0]  #256 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #256 (line in Coconut source)
                if _coconut_case_match_check_4:  #256 (line in Coconut source)
                    name = _coconut_match_set_name_name  #256 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #256 (line in Coconut source)
                if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #256 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Named(name), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #256 (line in Coconut source)
                try:  #257 (line in Coconut source)
                    _coconut_tre_check_0 = _give_up is _coconut_recursive_func_3  #257 (line in Coconut source)
                except _coconut.NameError:  #257 (line in Coconut source)
                    _coconut_tre_check_0 = False  #257 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #257 (line in Coconut source)
                    (msg, inp, pos, frames,) = (msg + "\n" + name, inp, pos, rest,)  #257 (line in Coconut source)
                    continue  #257 (line in Coconut source)
                else:  #257 (line in Coconut source)
                    return _coconut_tail_call_of(_give_up)(msg + "\n" + name, inp, pos, rest)  #257 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #258 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #258 (line in Coconut source)
                if TYPE_CHECKING:  #258 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #258 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #258 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #258 (line in Coconut source)
                    rest = _coconut.unmatched  #258 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #258 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #258 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #258 (line in Coconut source)
                if _coconut_case_match_check_4:  #258 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #258 (line in Coconut source)
                if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #258 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #258 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #258 (line in Coconut source)
                try:  #259 (line in Coconut source)
                    _coconut_tre_check_0 = _give_up is _coconut_recursive_func_3  #259 (line in Coconut source)
                except _coconut.NameError:  #259 (line in Coconut source)
                    _coconut_tre_check_0 = False  #259 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #259 (line in Coconut source)
                    (msg, inp, pos, frames,) = (msg, inp, pos, rest,)  #259 (line in Coconut source)
                    continue  #259 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    return _coconut_tail_call_of(_give_up)(msg, inp, pos, rest)  #259 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #260 (line in Coconut source)
            return Fail(inp.buf[pos - inp.base:], pos, msg)  #261 (line in Coconut source)
        return None  #252 (line in Coconut source)

_coconut_recursive_func_3 = _give_up  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give_up)  #252 (line in Coconut source)


_nullGet: Get[None] = Get(_Return(None))  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


# Running decoders:


@_coconut_tco  #270 (line in Coconut source)
def _start(m: Get[T.Any], bs: bytes, offset: int, done: bool) -> Decoder:  #270 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asGet(m), _Input(bs, offset, done), offset, (offset, None), ())  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #270 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _finished(decoder: Decoder) -> (_coconut.typing.Tuple[bytes, int, T.Any]):  #274 (line in Coconut source)
    _coconut_case_match_to_5 = decoder  #275 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #276 (line in Coconut source)
    if TYPE_CHECKING:  #276 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #276 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #276 (line in Coconut source)
        _coconut_match_set_name_offset = _coconut.unmatched  #276 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #276 (line in Coconut source)
        rest = _coconut.unmatched  #276 (line in Coconut source)
        offset = _coconut.unmatched  #276 (line in Coconut source)
        x = _coconut.unmatched  #276 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Done):  #276 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Done and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, Done, 'Done', 3)  #276 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #276 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_34[0]  #276 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut_match_temp_34[1]  #276 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_34[2]  #276 (line in Coconut source)
            _coconut_case_match_check_5 = True  #276 (line in Coconut source)
    if _coconut_case_match_check_5:  #276 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #276 (line in Coconut source)
        offset = _coconut_match_set_name_offset  #276 (line in Coconut source)
        x = _coconut_match_set_name_x  #276 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #276 (line in Coconut source)
        return (rest, offset, x)  #276 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #277 (line in Coconut source)
        if TYPE_CHECKING:  #277 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #277 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut.unmatched  #277 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #277 (line in Coconut source)
            offset = _coconut.unmatched  #277 (line in Coconut source)
            msg = _coconut.unmatched  #277 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Fail):  #277 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Fail and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, Fail, 'Fail', 3)  #277 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #277 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_match_temp_35[1]  #277 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_35[2]  #277 (line in Coconut source)
                _coconut_case_match_check_5 = True  #277 (line in Coconut source)
        if _coconut_case_match_check_5:  #277 (line in Coconut source)
            offset = _coconut_match_set_name_offset  #277 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #277 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #277 (line in Coconut source)
            return _coconut_tail_call_of(error)(  #277 (line in Coconut source)
                f"Data.Binary.Get.runGet at position {offset}: {msg}")  #278 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #280 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Partial):  #280 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Partial and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, Partial, 'Partial', 1)  #280 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #280 (line in Coconut source)
                _coconut_case_match_check_5 = True  #280 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #280 (line in Coconut source)
            return _coconut_tail_call_of(error)("Data.Binary.Get: a finished decoder needed more input")  #280 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #275 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Done) or _coconut.isinstance(_coconut_case_match_to_5, Fail) or _coconut.isinstance(_coconut_case_match_to_5, Partial):  #275 (line in Coconut source)
                _coconut.match_already_handled()  #275 (line in Coconut source)
            else:  #275 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #275 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #275 (line in Coconut source)

    raise _coconut_MatchError('match decoder:', _coconut_case_match_to_5)  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #274 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #283 (line in Coconut source)

def runGet(m: Get[_coconut_typevar_A_1], bs: bytes) -> _coconut_typevar_A_1:  #283 (line in Coconut source)
    """
    runGet :: Get a -> ByteString -> a
    -- raises an ErrorCall if m fails
    """  #287 (line in Coconut source)
    return _finished(_start(m, bs, 0, True))[2]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGet)  #283 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def runGetOrFail(m: Get[_coconut_typevar_A_2], bs: bytes) -> Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, _coconut_typevar_A_2])]:  #291 (line in Coconut source)
    """
    runGetOrFail :: Get a -> ByteString -> Either (ByteString, ByteOffset, String) (ByteString, ByteOffset, a)
    -- the unused input, how much was used, and the error or the result
    """  #295 (line in Coconut source)
    _coconut_case_match_to_6 = _start(m, bs, 0, True)  #296 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #297 (line in Coconut source)
    if TYPE_CHECKING:  #297 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #297 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #297 (line in Coconut source)
        _coconut_match_set_name_offset = _coconut.unmatched  #297 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #297 (line in Coconut source)
        rest = _coconut.unmatched  #297 (line in Coconut source)
        offset = _coconut.unmatched  #297 (line in Coconut source)
        x = _coconut.unmatched  #297 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Done):  #297 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is Done and _coconut.len(_coconut_case_match_to_6) == 3 else _coconut_match_data_fields(_coconut_case_match_to_6, Done, 'Done', 3)  #297 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #297 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_37[0]  #297 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut_match_temp_37[1]  #297 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_37[2]  #297 (line in Coconut source)
            _coconut_case_match_check_6 = True  #297 (line in Coconut source)
    if _coconut_case_match_check_6:  #297 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #297 (line in Coconut source)
        offset = _coconut_match_set_name_offset  #297 (line in Coconut source)
        x = _coconut_match_set_name_x  #297 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #297 (line in Coconut source)
        return _coconut_tail_call_of(Right)((rest, offset, x))  #297 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #298 (line in Coconut source)
        if TYPE_CHECKING:  #298 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #298 (line in Coconut source)
            _coconut_match_set_name_unused = _coconut.unmatched  #298 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #298 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #298 (line in Coconut source)
            unused = _coconut.unmatched  #298 (line in Coconut source)
            end = _coconut.unmatched  #298 (line in Coconut source)
            msg = _coconut.unmatched  #298 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Fail):  #298 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is Fail and _coconut.len(_coconut_case_match_to_6) == 3 else _coconut_match_data_fields(_coconut_case_match_to_6, Fail, 'Fail', 3)  #298 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #298 (line in Coconut source)
                _coconut_match_set_name_unused = _coconut_match_temp_38[0]  #298 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_38[1]  #298 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_38[2]  #298 (line in Coconut source)
                _coconut_case_match_check_6 = True  #298 (line in Coconut source)
        if _coconut_case_match_check_6:  #298 (line in Coconut source)
            unused = _coconut_match_set_name_unused  #298 (line in Coconut source)
            end = _coconut_match_set_name_end  #298 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #298 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #298 (line in Coconut source)
            return _coconut_tail_call_of(Left)((unused, end, msg))  #298 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #299 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Partial):  #299 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is Partial and _coconut.len(_coconut_case_match_to_6) == 1 else _coconut_match_data_fields(_coconut_case_match_to_6, Partial, 'Partial', 1)  #299 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #299 (line in Coconut source)
                _coconut_case_match_check_6 = True  #299 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #299 (line in Coconut source)
            return _coconut_tail_call_of(error)("Data.Binary.Get: a finished decoder needed more input")  #299 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #296 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Done) or _coconut.isinstance(_coconut_case_match_to_6, Fail) or _coconut.isinstance(_coconut_case_match_to_6, Partial):  #296 (line in Coconut source)
                _coconut.match_already_handled()  #296 (line in Coconut source)
            else:  #296 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #296 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #296 (line in Coconut source)

    raise _coconut_MatchError('match _start(m, bs, 0, True):', _coconut_case_match_to_6)  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetOrFail)  #291 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #302 (line in Coconut source)

def runGetState(m: Get[_coconut_typevar_A_3], bs: bytes, offset: int) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes, int]):  #302 (line in Coconut source)
    """
    runGetState :: Get a -> ByteString -> ByteOffset -> (a, ByteString, ByteOffset)
    """  #305 (line in Coconut source)
    _coconut_where_rest_0, _coconut_where_end_0, _coconut_where_x_0 = _finished(_start(m, bs, offset, True))  #307 (line in Coconut source)


    return (_coconut_where_x_0, _coconut_where_rest_0, _coconut_where_end_0)  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetState)  #302 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def runGetIncremental(m: Get[T.Any]) -> Decoder:  #310 (line in Coconut source)
    """
    runGetIncremental :: Get a -> Decoder a
    -- a decoder to give input to with pushChunk and pushEndOfInput
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(_start)(m, b"", 0, False)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetIncremental)  #310 (line in Coconut source)


if TYPE_CHECKING:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    def pushChunk(decoder: Decoder, bs: bytes) -> Decoder:  #318 (line in Coconut source)
        """
    pushChunk :: Decoder a -> ByteString -> Decoder a
    """  #318 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #318 (line in Coconut source)
            if _coconut.isinstance(decoder, Partial) or _coconut.isinstance(decoder, Done) or _coconut.isinstance(decoder, Fail):  #318 (line in Coconut source)
                pass  #318 (line in Coconut source)
            else:  #318 (line in Coconut source)
                _coconut.match_must_be_total(decoder)  #318 (line in Coconut source)
        if _coconut.isinstance(decoder, Partial):  #323 (line in Coconut source)
            resume = decoder.resume  #323 (line in Coconut source)
            return resume(Just(bs))  #323 (line in Coconut source)
        if _coconut.isinstance(decoder, Done):  #324 (line in Coconut source)
            rest = decoder.rest  #324 (line in Coconut source)
            offset = decoder.offset  #324 (line in Coconut source)
            x = decoder.value  #324 (line in Coconut source)
            return Done(rest + bs, offset, x)  #324 (line in Coconut source)
        if _coconut.isinstance(decoder, Fail):  #325 (line in Coconut source)
            unused = decoder.rest  #325 (line in Coconut source)
            end = decoder.offset  #325 (line in Coconut source)
            msg = decoder.msg  #325 (line in Coconut source)
            return Fail(unused + bs, end, msg)  #325 (line in Coconut source)


        raise _coconut.NotImplementedError  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    @_coconut_match_params('1 decoder, bs', {"decoder": 'Decoder', "bs": 'bytes', "return": 'Decoder'})  #318 (line in Coconut source)
    def pushChunk(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)
        """
    pushChunk :: Decoder a -> ByteString -> Decoder a
    """  #318 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #318 (line in Coconut source)
        if not _coconut_match_check_1:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Partial):  #323 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Partial and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Partial, 'Partial', 1)  #323 (line in Coconut source)
                    _coconut_match_set_name_bs = _coconut_match_temp_41  #323 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_42[0]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_1 = True  #323 (line in Coconut source)
            if _coconut_match_check_1:  #323 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #323 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #323 (line in Coconut source)

                return _coconut_tail_call_of(resume)(Just(bs))  #323 (line in Coconut source)

        if not _coconut_match_check_1:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #324 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #324 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Done):  #324 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Done and _coconut.len(_coconut_match_temp_43) == 3 else _coconut_match_data_fields(_coconut_match_temp_43, Done, 'Done', 3)  #324 (line in Coconut source)
                    _coconut_match_set_name_bs = _coconut_match_temp_44  #324 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_45[0]  #324 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_45[1]  #324 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_45[2]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_1 = True  #324 (line in Coconut source)
            if _coconut_match_check_1:  #324 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #324 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #324 (line in Coconut source)
                x = _coconut_match_set_name_x  #324 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #324 (line in Coconut source)

                return Done(rest + bs, offset, x)  #324 (line in Coconut source)

        if not _coconut_match_check_1:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #325 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #325 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Fail):  #325 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Fail and _coconut.len(_coconut_match_temp_46) == 3 else _coconut_match_data_fields(_coconut_match_temp_46, Fail, 'Fail', 3)  #325 (line in Coconut source)
                    _coconut_match_set_name_bs = _coconut_match_temp_47  #325 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_unused = _coconut_match_temp_48[0]  #325 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_48[1]  #325 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_48[2]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_1 = True  #325 (line in Coconut source)
            if _coconut_match_check_1:  #325 (line in Coconut source)
                unused = _coconut_match_set_name_unused  #325 (line in Coconut source)
                end = _coconut_match_set_name_end  #325 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #325 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #325 (line in Coconut source)

                return Fail(unused + bs, end, msg)  #325 (line in Coconut source)



        if _coconut_match_check_1 is False:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pushChunk', _coconut_match_args, _coconut_match_kwargs)  #318 (line in Coconut source)




@_coconut_tco  #328 (line in Coconut source)
def pushChunks(decoder: Decoder, chunks: _coconut.typing.Union[bytes, _coconut.typing.Iterable[bytes]]) -> Decoder:  #328 (line in Coconut source)
    """
    pushChunks :: Decoder a -> LazyByteString -> Decoder a
    -- takes a ByteString or an iterable of chunks
    """  #332 (line in Coconut source)
    if (_coconut.isinstance)(chunks, bytes):  #335 (line in Coconut source)
        return _coconut_tail_call_of(pushChunk)(decoder, chunks)  #334 (line in Coconut source)
    return reduce(pushChunk, chunks, decoder)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushChunks)  #328 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def pushEndOfInput(decoder: Decoder) -> Decoder:  #340 (line in Coconut source)
        """
    pushEndOfInput :: Decoder a -> Decoder a
    """  #340 (line in Coconut source)

        if _coconut.isinstance(decoder, Partial):  #345 (line in Coconut source)
            resume = decoder.resume  #345 (line in Coconut source)
            return resume(nothing)  #345 (line in Coconut source)
        return decoder  #346 (line in Coconut source)


# Reading bytes:


else:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    @_coconut_match_params('0 decoder', {"decoder": 'Decoder', "return": 'Decoder'})  #340 (line in Coconut source)
    def pushEndOfInput(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)
        """
    pushEndOfInput :: Decoder a -> Decoder a
    """  #340 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #340 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
        if not _coconut_match_check_2:  #345 (line in Coconut source)
            if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Partial):  #345 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Partial and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Partial, 'Partial', 1)  #345 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #345 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_50[0]  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_2 = True  #345 (line in Coconut source)
            if _coconut_match_check_2:  #345 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #345 (line in Coconut source)

                return _coconut_tail_call_of(resume)(nothing)  #345 (line in Coconut source)

        if not _coconut_match_check_2:  #346 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("decoder" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("decoder")  #346 (line in Coconut source)
                _coconut_match_set_name_decoder = _coconut_match_temp_51  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  #346 (line in Coconut source)
                    _coconut_match_check_2 = True  #346 (line in Coconut source)
            if _coconut_match_check_2:  #346 (line in Coconut source)
                decoder = _coconut_match_set_name_decoder  #346 (line in Coconut source)

                return decoder  #346 (line in Coconut source)






        if _coconut_match_check_2 is False:  #340 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pushEndOfInput', _coconut_match_args, _coconut_match_kwargs)  #340 (line in Coconut source)




@_coconut_tco  #352 (line in Coconut source)
def _take(n: int, buf: bytes, start: int, end: int, done: bool) -> T.Any:  #352 (line in Coconut source)
    if start + n <= end:  #353 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:start + n], start + n))  #353 (line in Coconut source)
    return None  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take)  #352 (line in Coconut source)


def getByteString(n: int) -> Get[bytes]:  #356 (line in Coconut source)
    """
    getByteString :: Int -> Get ByteString
    -- the next n bytes; fails if there aren't that many
    """  #360 (line in Coconut source)
    return Get(_Read(_coconut_partial(_take, max(n, 0))))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getByteString)  #356 (line in Coconut source)


getLazyByteString = getByteString  #364 (line in Coconut source)
getBytes = getByteString  #365 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def skip(n: int) -> Get[Unit]:  #368 (line in Coconut source)
    """
    skip :: Int -> Get ()
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(getByteString(n).__fmap__)(const(()))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def _take_to_nul(buf: bytes, start: int, end: int, done: bool) -> T.Any:  #375 (line in Coconut source)
    _coconut_where_nul_0 = buf.find(b"\0", start, end)  #377 (line in Coconut source)


    #: getLazyByteStringNul :: Get ByteString
    #: -- the bytes before the next NUL byte, which is also read
    if _coconut_where_nul_0 >= 0:  #376 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:_coconut_where_nul_0], _coconut_where_nul_0 + 1))  #376 (line in Coconut source)
    return None  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_to_nul)  #375 (line in Coconut source)


getLazyByteStringNul: Get[bytes] = Get(_Read(_take_to_nul))  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def _take_rest(buf: bytes, start: int, end: int, done: bool) -> T.Any:  #385 (line in Coconut source)
    if done:  #386 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:end], end))  #386 (line in Coconut source)
    return None  #386 (line in Coconut source)


#: getRemainingLazyByteString :: Get ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_rest)  #385 (line in Coconut source)


getRemainingLazyByteString: Get[bytes] = Get(_Read(_take_rest))  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _count_rest(buf: bytes, start: int, end: int, done: bool) -> T.Any:  #393 (line in Coconut source)
    if done:  #394 (line in Coconut source)
        return _coconut_tail_call_of(Right)((end - start, start))  #394 (line in Coconut source)
    return None  #394 (line in Coconut source)


#: remaining :: Get Int64
#: -- how many bytes are left (which has to read all of the input)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count_rest)  #393 (line in Coconut source)


remaining: Get[int] = Get(_Read(_count_rest))  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #399 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def _at_end(buf: bytes, start: int, end: int, done: bool) -> T.Any:  #402 (line in Coconut source)
    if start < end or done:  #403 (line in Coconut source)
        return _coconut_tail_call_of(Right)((start == end, start))  #403 (line in Coconut source)
    return None  #403 (line in Coconut source)


#: isEmpty :: Get Bool
#: -- whether all of the input has been read
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_end)  #402 (line in Coconut source)


isEmpty: Get[bool] = Get(_Read(_at_end))  #408 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #408 (line in Coconut source)

#: bytesRead :: Get Int64
#: -- how many bytes have been read (since the start of the nearest isolate)
bytesRead: Get[int] = Get(_BytesRead())  #412 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #412 (line in Coconut source)


# Combinators:


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #418 (line in Coconut source)

def isolate(n: int, m: Get[_coconut_typevar_A_4]) -> Get[_coconut_typevar_A_4]:  #418 (line in Coconut source)
    """
    isolate :: Int -> Get a -> Get a
    -- runs m on just the next n bytes, and fails if it doesn't use them all
    """  #422 (line in Coconut source)
    return Get(_Isolate(n, m) if n >= 0 else _Fail("isolate: negative size"))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isolate)  #418 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #426 (line in Coconut source)

def lookAhead(m: Get[_coconut_typevar_A_5]) -> Get[_coconut_typevar_A_5]:  #426 (line in Coconut source)
    """
    lookAhead :: Get a -> Get a
    -- runs m without consuming its input
    """  #430 (line in Coconut source)
    return Get(_LookAhead(m, const(False)))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #426 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #434 (line in Coconut source)

def lookAheadM(m: Get[Maybe[_coconut_typevar_A_6]]) -> Get[Maybe[_coconut_typevar_A_6]]:  #434 (line in Coconut source)
    """
    lookAheadM :: Get (Maybe a) -> Get (Maybe a)
    -- runs m, and only consumes its input if it returns a Just
    """  #438 (line in Coconut source)
    return Get(_LookAhead(m, (_coconut_complex_partial(isinstance, {1: Just}, 2, ()))))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAheadM)  #434 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #442 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #442 (line in Coconut source)

def lookAheadE(m: Get[Either[_coconut_typevar_A_7, _coconut_typevar_B_3]]) -> Get[Either[_coconut_typevar_A_7, _coconut_typevar_B_3]]:  #442 (line in Coconut source)
    """
    lookAheadE :: Get (Either a b) -> Get (Either a b)
    -- runs m, and only consumes its input if it returns a Right
    """  #446 (line in Coconut source)
    return Get(_LookAhead(m, (_coconut_complex_partial(isinstance, {1: Right}, 2, ()))))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAheadE)  #442 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #450 (line in Coconut source)

def label(name: str, m: Get[_coconut_typevar_A_8]) -> Get[_coconut_typevar_A_8]:  #450 (line in Coconut source)
    """
    label :: String -> Get a -> Get a
    -- if m fails, adds name to the error message, on a line of its own
    """  #454 (line in Coconut source)
    return Get(_Label(name, m))  #455 (line in Coconut source)


# Decoding numbers (the results are Python ints and floats):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #450 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def _get_int(size: int, order: T.Literal["big", "little"], signed: bool) -> Get[int]:  #461 (line in Coconut source)
    return _coconut_tail_call_of(getByteString(size).__fmap__)(lambda bs: int.from_bytes(bs, order, signed=signed))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_int)  #461 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def _get_float(fmt: str, size: int) -> Get[float]:  #465 (line in Coconut source)
    return _coconut_tail_call_of(getByteString(size).__fmap__)(_coconut_base_compose(_struct.Struct(fmt).unpack, (_coconut.operator.itemgetter((0)), 0, False)))  #466 (line in Coconut source)


#: getWord8 :: Get Word8
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_float)  #465 (line in Coconut source)


getWord8: Get[int] = _get_int(1, "big", False)  #470 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #470 (line in Coconut source)

#: getInt8 :: Get Int8
getInt8: Get[int] = _get_int(1, "big", True)  #473 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #473 (line in Coconut source)

#: getWord16be :: Get Word16
getWord16be: Get[int] = _get_int(2, "big", False)  #476 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #476 (line in Coconut source)

#: getWord32be :: Get Word32
getWord32be: Get[int] = _get_int(4, "big", False)  #479 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #479 (line in Coconut source)

#: getWord64be :: Get Word64
getWord64be: Get[int] = _get_int(8, "big", False)  #482 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #482 (line in Coconut source)

#: getInt16be :: Get Int16
getInt16be: Get[int] = _get_int(2, "big", True)  #485 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #485 (line in Coconut source)

#: getInt32be :: Get Int32
getInt32be: Get[int] = _get_int(4, "big", True)  #488 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #488 (line in Coconut source)

#: getInt64be :: Get Int64
getInt64be: Get[int] = _get_int(8, "big", True)  #491 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #491 (line in Coconut source)

#: getFloatbe :: Get Float
getFloatbe: Get[float] = _get_float(">f", 4)  #494 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #494 (line in Coconut source)

#: getDoublebe :: Get Double
getDoublebe: Get[float] = _get_float(">d", 8)  #497 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #497 (line in Coconut source)

#: getWord16le :: Get Word16
getWord16le: Get[int] = _get_int(2, "little", False)  #500 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #500 (line in Coconut source)

#: getWord32le :: Get Word32
getWord32le: Get[int] = _get_int(4, "little", False)  #503 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #503 (line in Coconut source)

#: getWord64le :: Get Word64
getWord64le: Get[int] = _get_int(8, "little", False)  #506 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #506 (line in Coconut source)

#: getInt16le :: Get Int16
getInt16le: Get[int] = _get_int(2, "little", True)  #509 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #509 (line in Coconut source)

#: getInt32le :: Get Int32
getInt32le: Get[int] = _get_int(4, "little", True)  #512 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #512 (line in Coconut source)

#: getInt64le :: Get Int64
getInt64le: Get[int] = _get_int(8, "little", True)  #515 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #515 (line in Coconut source)

#: getFloatle :: Get Float
getFloatle: Get[float] = _get_float("<f", 4)  #518 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #518 (line in Coconut source)

#: getDoublele :: Get Double
getDoublele: Get[float] = _get_float("<d", 8)  #521 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #521 (line in Coconut source)

#: getWord16host :: Get Word16
getWord16host: Get[int] = _get_int(2, _sys.byteorder, False)  #524 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #524 (line in Coconut source)

#: getWord32host :: Get Word32
getWord32host: Get[int] = _get_int(4, _sys.byteorder, False)  #527 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #527 (line in Coconut source)

#: getWord64host :: Get Word64
getWord64host: Get[int] = _get_int(8, _sys.byteorder, False)  #530 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #530 (line in Coconut source)

#: getInt16host :: Get Int16
getInt16host: Get[int] = _get_int(2, _sys.byteorder, True)  #533 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #533 (line in Coconut source)

#: getInt32host :: Get Int32
getInt32host: Get[int] = _get_int(4, _sys.byteorder, True)  #536 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #536 (line in Coconut source)

#: getInt64host :: Get Int64
getInt64host: Get[int] = _get_int(8, _sys.byteorder, True)  #539 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #539 (line in Coconut source)

#: getFloathost :: Get Float
getFloathost: Get[float] = _get_float("=f", 4)  #542 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #542 (line in Coconut source)

#: getDoublehost :: Get Double
getDoublehost: Get[float] = _get_float("=d", 8)  #545 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #545 (line in Coconut source)

getWordhost = getWord64host  #547 (line in Coconut source)
getInthost = getInt64host  #548 (line in Coconut source)


__all__ = [  #551 (line in Coconut source)
    "Get",  #552 (line in Coconut source)
    "asGet",  #553 (line in Coconut source)
    "runGet",  #554 (line in Coconut source)
    "runGetOrFail",  #555 (line in Coconut source)
    "ByteOffset",  #556 (line in Coconut source)
    "Decoder",  #557 (line in Coconut source)
    "Fail",  #558 (line in Coconut source)
    "Partial",  #559 (line in Coconut source)
    "Done",  #560 (line in Coconut source)
    "runGetIncremental",  #561 (line in Coconut source)
    "pushChunk",  #562 (line in Coconut source)
    "pushChunks",  #563 (line in Coconut source)
    "pushEndOfInput",  #564 (line in Coconut source)
    "runGetState",  #565 (line in Coconut source)
    "skip",  #566 (line in Coconut source)
    "isEmpty",  #567 (line in Coconut source)
    "bytesRead",  #568 (line in Coconut source)
    "isolate",  #569 (line in Coconut source)
    "lookAhead",  #570 (line in Coconut source)
    "lookAheadM",  #571 (line in Coconut source)
    "lookAheadE",  #572 (line in Coconut source)
    "label",  #573 (line in Coconut source)
    "getByteString",  #574 (line in Coconut source)
    "getLazyByteString",  #575 (line in Coconut source)
    "getLazyByteStringNul",  #576 (line in Coconut source)
    "getRemainingLazyByteString",  #577 (line in Coconut source)
    "getBytes",  #578 (line in Coconut source)
    "remaining",  #579 (line in Coconut source)
    "getWord8",  #580 (line in Coconut source)
    "getInt8",  #581 (line in Coconut source)
    "getWordhost",  #582 (line in Coconut source)
    "getInthost",  #583 (line in Coconut source)
    "getWord16be",  #584 (line in Coconut source)
    "getWord32be",  #585 (line in Coconut source)
    "getWord64be",  #586 (line in Coconut source)
    "getInt16be",  #587 (line in Coconut source)
    "getInt32be",  #588 (line in Coconut source)
    "getInt64be",  #589 (line in Coconut source)
    "getFloatbe",  #590 (line in Coconut source)
    "getDoublebe",  #591 (line in Coconut source)
    "getWord16le",  #592 (line in Coconut source)
    "getWord32le",  #593 (line in Coconut source)
    "getWord64le",  #594 (line in Coconut source)
    "getInt16le",  #595 (line in Coconut source)
    "getInt32le",  #596 (line in Coconut source)
    "getInt64le",  #597 (line in Coconut source)
    "getFloatle",  #598 (line in Coconut source)
    "getDoublele",  #599 (line in Coconut source)
    "getWord16host",  #600 (line in Coconut source)
    "getWord32host",  #601 (line in Coconut source)
    "getWord64host",  #602 (line in Coconut source)
    "getInt16host",  #603 (line in Coconut source)
    "getInt32host",  #604 (line in Coconut source)
    "getInt64host",  #605 (line in Coconut source)
    "getFloathost",  #606 (line in Coconut source)
    "getDoublehost"]  #607 (line in Coconut source)
