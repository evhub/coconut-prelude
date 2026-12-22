#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1be7f41f

# Compiled with Coconut version 3.4.0-post_dev11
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

    runGet(packet(), b"\x01\x00\x03abc") == (1, b"abc")

runGetIncremental decodes input that arrives in pieces: it returns a
Decoder that's Partial (a function to give the next piece to) until there's
enough input. Long chains of binds run in constant stack space.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)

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


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_Get(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('action',)  #27 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Get[_coconut.typing.Any]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def action(self) -> 'T.Any':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_Get(_coconut.typing.NamedTuple("Get", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class Get(_coconut_data_fields_Get[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
    """
    data Get a
    -- a decoder; as an Alternative, x `alt` y runs y from where x started
    --  if x fails
    """  #32 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('action',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        action: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    @staticmethod  #33 (line in Coconut source)
    def __pure__(x: T.Any) -> Get[T.Any]:  #34 (line in Coconut source)
        return Get(_Return(x))  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Get[_coconut_typevar_B_0]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: Get(_Return(func(x))))  #36 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Get[_coconut_typevar_B_1]]) -> Get[_coconut_typevar_B_1]:  #38 (line in Coconut source)
        return Get(Bind(self, func))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __fail__(msg: str) -> Get[T.Any]:  #41 (line in Coconut source)
        return Get(_Fail(msg))  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __empty__() -> Get[T.Any]:  #44 (line in Coconut source)
        return Get(_Fail("Data.Binary.Get(Alternative).empty"))  #44 (line in Coconut source)


    def __alt__(self, other: Get[_coconut_typevar_B_2]) -> Get[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #46 (line in Coconut source)
        return Get(_Alt(self, other))  #46 (line in Coconut source)


    def __repr__(self) -> str:  #48 (line in Coconut source)
        return "<Get>"  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #48 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def asGet(m: T.Any) -> Get[T.Any]:  #51 (line in Coconut source)
    """
    asGet :: Get a -> Get a
    -- resolves placeholders like pure(x) to Get
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullGet)  #56 (line in Coconut source)


#: how many bytes had been read when something happened
if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGet)  #51 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    ByteOffset: _coconut.typing.TypeAlias = 'int'  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    ByteOffset = _coconut_type_alias('ByteOffset', 'int', _coconut.globals())  #60 (line in Coconut source)



class _coconut_union_Decoder(_coconut.union_base):  #63 (line in Coconut source)
    """
    data Decoder a = Fail ByteString ByteOffset String
                   | Partial (Maybe ByteString -> Decoder a)
                   | Done ByteString ByteOffset a
    -- the state of a decoder: finished, with the input it didn't use, or
    --  waiting for the next piece of input (Nothing if there isn't any)
    """  #70 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Fail], _coconut.typing.Type[Partial], _coconut.typing.Type[Done]], ...]]'  #63 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Decoder]]'  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        _coconut_union_variants = ('Fail', 'Partial', 'Done')  #63 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Decoder'))(_coconut_union_Decoder)  #63 (line in Coconut source)
class Fail(_coconut_union_Decoder, _coconut.typing.NamedTuple("Fail", [("rest", 'bytes'), ("offset", 'int'), ("msg", 'str')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('rest', 'offset', 'msg')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        rest: bytes  #71 (line in Coconut source)
        offset: int  #71 (line in Coconut source)
        msg: str  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, offset, msg,) = _coconut.data_field_getters(3)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'offset', 'msg'))  #71 (line in Coconut source)
class Partial(_coconut_union_Decoder, _coconut.typing.NamedTuple("Partial", [("resume", '_coconut.typing.Callable[[Maybe[bytes]], T.Any]')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('resume',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        resume: _coconut.typing.Callable[[Maybe[bytes]], T.Any]  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #72 (line in Coconut source)
class Done(_coconut_union_Decoder, _coconut.typing.NamedTuple("Done", [("rest", 'bytes'), ("offset", 'int'), ("value", 'T.Any')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('rest', 'offset', 'value')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        rest: bytes  #73 (line in Coconut source)
        offset: int  #73 (line in Coconut source)
        value: T.Any  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, offset, value,) = _coconut.data_field_getters(3)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'offset', 'value'))  #73 (line in Coconut source)


# What a Get can hold (besides a Bind), for _run to interpret:


if TYPE_CHECKING:  #63 (line in Coconut source)
    Decoder = Fail | Partial | Done  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _coconut_union_Decoder.__union_variants__ = (Fail, Partial, Done)  #63 (line in Coconut source)
    _coconut_union_Decoder.__union__ = _coconut_union_Decoder  #63 (line in Coconut source)
    Decoder = _coconut_union_Decoder  #63 (line in Coconut source)

class _Return(_coconut.collections.namedtuple("_Return", ('x',))):  #79 (line in Coconut source)
    """pure(x)."""  #80 (line in Coconut source)


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('x',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

class _Fail(_coconut.collections.namedtuple("_Fail", ('msg',))):  #83 (line in Coconut source)
    """fail(msg)."""  #84 (line in Coconut source)


    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('msg',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class _Read(_coconut.collections.namedtuple("_Read", ('step',))):  #87 (line in Coconut source)
    """
    Reads some input: step(buf, start, end, done) returns Right((result, new
    start)), Left(an error message), or None if it needs more than what's in
    buf[start:end] (which is an error if done, when there won't be more).
    """  #92 (line in Coconut source)


    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('step',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

class _BytesRead(_coconut.collections.namedtuple("_BytesRead", ())):  #95 (line in Coconut source)
    """bytesRead."""  #96 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ()  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

class _Alt(_coconut.collections.namedtuple("_Alt", ('first', 'second'))):  #99 (line in Coconut source)
    """first `alt` second."""  #100 (line in Coconut source)


    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('first', 'second')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)

class _LookAhead(_coconut.collections.namedtuple("_LookAhead", ('m', 'keep'))):  #103 (line in Coconut source)
    """Runs m, and goes back to where it started unless keep(m's result)."""  #104 (line in Coconut source)


    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('m', 'keep')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, keep,) = _coconut.data_field_getters(2)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

class _Isolate(_coconut.collections.namedtuple("_Isolate", ('n', 'm'))):  #107 (line in Coconut source)
    """Runs m on exactly the next n bytes."""  #108 (line in Coconut source)


    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('n', 'm')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n, m,) = _coconut.data_field_getters(2)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class _Label(_coconut.collections.namedtuple("_Label", ('name', 'm'))):  #111 (line in Coconut source)
    """Adds name to m's error messages."""  #112 (line in Coconut source)


# The interpreter. The input is a buffer and the position that it starts at;
#  all other positions are absolute. A window is the position that bytesRead
#  counts from and the one that input can be read up to (None if there's no
#  limit), which isolate changes. The frames are what's left to do, as a
#  linked list, (frame, rest) or (): a function from a Bind, or one of the
#  data types below.


    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('name', 'm')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, m,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class _Input(_coconut.collections.namedtuple("_Input", ('buf', 'base', 'done'))):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('buf', 'base', 'done')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (buf, base, done,) = _coconut.data_field_getters(3)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)



class _Or(_coconut.collections.namedtuple("_Or", ('second', 'pos', 'window'))):  #126 (line in Coconut source)
    """If this fails, runs second from pos."""  #127 (line in Coconut source)


    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('second', 'pos', 'window')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (second, pos, window,) = _coconut.data_field_getters(3)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)

class _Back(_coconut.collections.namedtuple("_Back", ('pos', 'keep'))):  #130 (line in Coconut source)
    """Goes back to pos unless keep(the result)."""  #131 (line in Coconut source)


    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('pos', 'keep')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos, keep,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)

class _EndIsolate(_coconut.collections.namedtuple("_EndIsolate", ('window',))):  #134 (line in Coconut source)
    """Checks that everything in the window was read, and goes back to the one outside it."""  #135 (line in Coconut source)


    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('window',)  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (window,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)

class _Named(_coconut.collections.namedtuple("_Named", ('name',))):  #138 (line in Coconut source)
    """Adds name to an error message."""  #139 (line in Coconut source)


    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('name',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def _run(m: Get[T.Any], inp: _Input, pos: int, window: T.Any, frames: T.Any) -> Decoder:  #142 (line in Coconut source)
    while True:  #142 (line in Coconut source)
        _coconut_case_match_to_0 = m.action  #143 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #144 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
            inner = _coconut_sentinel  #144 (line in Coconut source)
            func = _coconut_sentinel  #144 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind):  #144 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  #144 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #144 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #144 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0[1]  #144 (line in Coconut source)
                _coconut_case_match_check_0 = True  #144 (line in Coconut source)
        if _coconut_case_match_check_0:  #144 (line in Coconut source)
            if _coconut_match_set_name_inner is not _coconut_sentinel:  #144 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #144 (line in Coconut source)
            if _coconut_match_set_name_func is not _coconut_sentinel:  #144 (line in Coconut source)
                func = _coconut_match_set_name_func  #144 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
            try:  #145 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #145 (line in Coconut source)
            except _coconut.NameError:  #145 (line in Coconut source)
                _coconut_tre_check_0 = False  #145 (line in Coconut source)
            if _coconut_tre_check_0:  #145 (line in Coconut source)
                (m, inp, pos, window, frames,) = (asGet(inner), inp, pos, window, (func, frames),)  #145 (line in Coconut source)
                continue  #145 (line in Coconut source)
            else:  #145 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asGet(inner), inp, pos, window, (func, frames))  #145 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
                x = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #146 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #146 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #146 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #146 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_case_match_check_0:  #146 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #146 (line in Coconut source)
                    x = _coconut_match_set_name_x  #146 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, inp, pos, window, frames)  #147 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
                msg = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Fail):  #148 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Fail, '_Fail', 1)  #148 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #148 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_2[0]  #148 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_case_match_check_0:  #148 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #148 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #148 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
                return _coconut_tail_call_of(_give_up)(msg, inp, pos, frames)  #149 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_sentinel  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #150 (line in Coconut source)
                step = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Read):  #150 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Read, '_Read', 1)  #150 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #150 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_3[0]  #150 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_case_match_check_0:  #150 (line in Coconut source)
                if _coconut_match_set_name_step is not _coconut_sentinel:  #150 (line in Coconut source)
                    step = _coconut_match_set_name_step  #150 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
                return _coconut_tail_call_of(_step)(step, inp, pos, window, frames)  #151 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _BytesRead):  #152 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _BytesRead, '_BytesRead', 0)  #152 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #152 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(pos - window[0], inp, pos, window, frames)  #153 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_sentinel  #154 (line in Coconut source)
            _coconut_match_set_name_second = _coconut_sentinel  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
                first = _coconut_sentinel  #154 (line in Coconut source)
                second = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #154 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #154 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #154 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_5[0]  #154 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_5[1]  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_0:  #154 (line in Coconut source)
                if _coconut_match_set_name_first is not _coconut_sentinel:  #154 (line in Coconut source)
                    first = _coconut_match_set_name_first  #154 (line in Coconut source)
                if _coconut_match_set_name_second is not _coconut_sentinel:  #154 (line in Coconut source)
                    second = _coconut_match_set_name_second  #154 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
                try:  #155 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #155 (line in Coconut source)
                except _coconut.NameError:  #155 (line in Coconut source)
                    _coconut_tre_check_0 = False  #155 (line in Coconut source)
                if _coconut_tre_check_0:  #155 (line in Coconut source)
                    (m, inp, pos, window, frames,) = (asGet(first), inp, pos, window, (_Or(second, pos, window), frames),)  #155 (line in Coconut source)
                    continue  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asGet(first), inp, pos, window, (_Or(second, pos, window), frames))  #155 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #156 (line in Coconut source)
            _coconut_match_set_name_ahead = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_match_set_name_keep = _coconut_sentinel  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #156 (line in Coconut source)
                ahead = _coconut_sentinel  #156 (line in Coconut source)
                keep = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #156 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 2)  #156 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #156 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_6[0]  #156 (line in Coconut source)
                    _coconut_match_set_name_keep = _coconut_match_temp_6[1]  #156 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_0:  #156 (line in Coconut source)
                if _coconut_match_set_name_ahead is not _coconut_sentinel:  #156 (line in Coconut source)
                    ahead = _coconut_match_set_name_ahead  #156 (line in Coconut source)
                if _coconut_match_set_name_keep is not _coconut_sentinel:  #156 (line in Coconut source)
                    keep = _coconut_match_set_name_keep  #156 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
                try:  #157 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #157 (line in Coconut source)
                except _coconut.NameError:  #157 (line in Coconut source)
                    _coconut_tre_check_0 = False  #157 (line in Coconut source)
                if _coconut_tre_check_0:  #157 (line in Coconut source)
                    (m, inp, pos, window, frames,) = (asGet(ahead), inp, pos, window, (_Back(pos, keep), frames),)  #157 (line in Coconut source)
                    continue  #157 (line in Coconut source)
                else:  #157 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asGet(ahead), inp, pos, window, (_Back(pos, keep), frames))  #157 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #158 (line in Coconut source)
            _coconut_match_set_name_isolated = _coconut_sentinel  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
                n = _coconut_sentinel  #158 (line in Coconut source)
                isolated = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Isolate):  #158 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Isolate, '_Isolate', 2)  #158 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #158 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_7[0]  #158 (line in Coconut source)
                    _coconut_match_set_name_isolated = _coconut_match_temp_7[1]  #158 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_case_match_check_0:  #158 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #158 (line in Coconut source)
                    n = _coconut_match_set_name_n  #158 (line in Coconut source)
                if _coconut_match_set_name_isolated is not _coconut_sentinel:  #158 (line in Coconut source)
                    isolated = _coconut_match_set_name_isolated  #158 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
                end = pos + n if window[1] is None else min(pos + n, window[1])  #159 (line in Coconut source)
                try:  #160 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #160 (line in Coconut source)
                except _coconut.NameError:  #160 (line in Coconut source)
                    _coconut_tre_check_0 = False  #160 (line in Coconut source)
                if _coconut_tre_check_0:  #160 (line in Coconut source)
                    (m, inp, pos, window, frames,) = (asGet(isolated), inp, pos, (pos, end), (_EndIsolate(window), frames),)  #160 (line in Coconut source)
                    continue  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asGet(isolated), inp, pos, (pos, end), (_EndIsolate(window), frames))  #160 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #161 (line in Coconut source)
            _coconut_match_set_name_labelled = _coconut_sentinel  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
                name = _coconut_sentinel  #161 (line in Coconut source)
                labelled = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #161 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #161 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #161 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_8[0]  #161 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_8[1]  #161 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_0:  #161 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #161 (line in Coconut source)
                    name = _coconut_match_set_name_name  #161 (line in Coconut source)
                if _coconut_match_set_name_labelled is not _coconut_sentinel:  #161 (line in Coconut source)
                    labelled = _coconut_match_set_name_labelled  #161 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
                try:  #162 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #162 (line in Coconut source)
                except _coconut.NameError:  #162 (line in Coconut source)
                    _coconut_tre_check_0 = False  #162 (line in Coconut source)
                if _coconut_tre_check_0:  #162 (line in Coconut source)
                    (m, inp, pos, window, frames,) = (asGet(labelled), inp, pos, window, (_Named(name), frames),)  #162 (line in Coconut source)
                    continue  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asGet(labelled), inp, pos, window, (_Named(name), frames))  #162 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #163 (line in Coconut source)
            raise TypeError("not a Get: {_coconut_format_0!r}".format(_coconut_format_0=(m)))  #164 (line in Coconut source)
        return None  #142 (line in Coconut source)

_coconut_recursive_func_0 = _run  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #142 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _step(step: T.Any, inp: _Input, pos: int, window: T.Any, frames: T.Any) -> Decoder:  #167 (line in Coconut source)
    have = inp.base + len(inp.buf)  #168 (line in Coconut source)
    limited = window[1] is not None and window[1] <= have  #169 (line in Coconut source)
    end = window[1] if limited else have  #170 (line in Coconut source)
    _coconut_case_match_to_1 = step(inp.buf, pos - inp.base, end - inp.base, inp.done or limited)  #171 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #172 (line in Coconut source)
    _coconut_match_temp_9 = False  #172 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #172 (line in Coconut source)
    _coconut_match_set_name_new_start = _coconut_sentinel  #172 (line in Coconut source)
    if TYPE_CHECKING:  #172 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #172 (line in Coconut source)
        x = _coconut_sentinel  #172 (line in Coconut source)
        new_start = _coconut_sentinel  #172 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #172 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  #172 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #172 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_temp_10[0]  #172 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #172 (line in Coconut source)
                _coconut_match_temp_9 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #172 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #172 (line in Coconut source)
                _coconut_match_set_name_new_start = _coconut_match_temp_11[1]  #172 (line in Coconut source)
                _coconut_case_match_check_1 = True  #172 (line in Coconut source)
    if _coconut_case_match_check_1:  #172 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #172 (line in Coconut source)
            x = _coconut_match_set_name_x  #172 (line in Coconut source)
        if _coconut_match_set_name_new_start is not _coconut_sentinel:  #172 (line in Coconut source)
            new_start = _coconut_match_set_name_new_start  #172 (line in Coconut source)
    if _coconut_case_match_check_1 and (_coconut_match_temp_9):  #172 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, new_start)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #172 (line in Coconut source)
        return _coconut_tail_call_of(_succeed)(x, inp, inp.base + new_start, window, frames)  #173 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #174 (line in Coconut source)
        _coconut_match_set_name_msg = _coconut_sentinel  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #174 (line in Coconut source)
            msg = _coconut_sentinel  #174 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #174 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  #174 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #174 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_12[0]  #174 (line in Coconut source)
                _coconut_case_match_check_1 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_1:  #174 (line in Coconut source)
            if _coconut_match_set_name_msg is not _coconut_sentinel:  #174 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #174 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #174 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)(msg, inp, pos, frames)  #175 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #176 (line in Coconut source)
        _coconut_case_match_check_1 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_1 and not (inp.done or limited):  #176 (line in Coconut source)
            _coconut_case_match_check_1 = False  #176 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                assert inp.done or limited  #176 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)("not enough bytes", inp, pos, frames)  #177 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #178 (line in Coconut source)
        return Partial(_coconut_partial(_resume, step, _trimmed(inp, pos, frames), pos, window, frames))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #167 (line in Coconut source)


def _trimmed(inp: _Input, pos: int, frames: T.Any) -> _Input:  #182 (line in Coconut source)
    """Drops the input that's been read, unless something could go back to it."""  #183 (line in Coconut source)
    return inp if _goes_back(frames) else _Input(inp.buf[pos - inp.base:], pos, inp.done)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trimmed)  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _goes_back(frames: T.Any) -> bool:  #187 (line in Coconut source)
    while True:  #187 (line in Coconut source)
        _coconut_case_match_to_2 = frames  #188 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_match_temp_13 = False  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #189 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #189 (line in Coconut source)
            _coconut_match_temp_13 = _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)  #189 (line in Coconut source)
            _coconut_case_match_check_2 = True  #189 (line in Coconut source)
        if _coconut_case_match_check_2:  #189 (line in Coconut source)
            _coconut_case_match_check_2 = False  #189 (line in Coconut source)
            if not _coconut_case_match_check_2:  #189 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_2[0]  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _Or):  #189 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, _Or, '_Or', 3)  #189 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #189 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #189 (line in Coconut source)

            if not _coconut_case_match_check_2:  #189 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_2[0]  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Back):  #189 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, _Back, '_Back', 2)  #189 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #189 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #189 (line in Coconut source)


        if _coconut_case_match_check_2 and (_coconut_match_temp_13):  #189 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(_, _, _) | _Back(_, _), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #189 (line in Coconut source)
            return True  #190 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #191 (line in Coconut source)
            _coconut_match_temp_18 = False  #191 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #191 (line in Coconut source)
                rest = _coconut_sentinel  #191 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #191 (line in Coconut source)
                _coconut_match_temp_18 = _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)  #191 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #191 (line in Coconut source)
                _coconut_case_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_case_match_check_2:  #191 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #191 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #191 (line in Coconut source)
            if _coconut_case_match_check_2 and (_coconut_match_temp_18):  #191 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #191 (line in Coconut source)
                try:  #192 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_back is _coconut_recursive_func_1  #192 (line in Coconut source)
                except _coconut.NameError:  #192 (line in Coconut source)
                    _coconut_tre_check_0 = False  #192 (line in Coconut source)
                if _coconut_tre_check_0:  #192 (line in Coconut source)
                    (frames,) = (rest,)  #192 (line in Coconut source)
                    continue  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_back)(rest)  #192 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #193 (line in Coconut source)
            return False  #194 (line in Coconut source)
        return None  #187 (line in Coconut source)

_coconut_recursive_func_1 = _goes_back  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_goes_back)  #187 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _resume(step: T.Any, inp: _Input, pos: int, window: T.Any, frames: T.Any, chunk: Maybe[bytes]) -> Decoder:  #197 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #197 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(step: T.Any, inp: _Input, pos: int, window: T.Any, frames: T.Any, chunk: Maybe[bytes]) -> None:  #197 (line in Coconut source)
        if _coconut.isinstance(chunk, Just) or _coconut.isinstance(chunk, Nothing):  #197 (line in Coconut source)
            pass  #197 (line in Coconut source)
        else:  #197 (line in Coconut source)
            _coconut.match_must_be_total(chunk)  #197 (line in Coconut source)

else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('6 step, inp, pos, window, frames, chunk', {"step": 'T.Any', "inp": '_Input', "pos": 'int', "window": 'T.Any', "frames": 'T.Any', "chunk": 'Maybe[bytes]', "return": 'Decoder'})  #198 (line in Coconut source)
    def _resume(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #197 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #197 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #197 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #197 (line in Coconut source)
        if not _coconut_match_check_0:  #199 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 6)) and (_coconut.isinstance(_coconut_match_args[5], Just)):  #199 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #199 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_inp = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_frames = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #199 (line in Coconut source)
                if TYPE_CHECKING:  #199 (line in Coconut source)
                    step = _coconut_sentinel  #199 (line in Coconut source)
                    inp = _coconut_sentinel  #199 (line in Coconut source)
                    pos = _coconut_sentinel  #199 (line in Coconut source)
                    window = _coconut_sentinel  #199 (line in Coconut source)
                    frames = _coconut_sentinel  #199 (line in Coconut source)
                    more = _coconut_sentinel  #199 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("step" not in _coconut_match_kwargs) and ("inp" not in _coconut_match_kwargs) and ("pos" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs) and ("frames" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_args[0]  #199 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_args[1]  #199 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_args[2]  #199 (line in Coconut source)
                    _coconut_match_set_name_window = _coconut_match_args[3]  #199 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_args[4]  #199 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[5]  #199 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Just):  #199 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  #199 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #199 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_20[0]  #199 (line in Coconut source)
                            if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                _coconut_match_check_0 = True  #199 (line in Coconut source)
                if _coconut_match_check_0:  #199 (line in Coconut source)
                    if _coconut_match_set_name_step is not _coconut_sentinel:  #199 (line in Coconut source)
                        step = _coconut_match_set_name_step  #199 (line in Coconut source)
                    if _coconut_match_set_name_inp is not _coconut_sentinel:  #199 (line in Coconut source)
                        inp = _coconut_match_set_name_inp  #199 (line in Coconut source)
                    if _coconut_match_set_name_pos is not _coconut_sentinel:  #199 (line in Coconut source)
                        pos = _coconut_match_set_name_pos  #199 (line in Coconut source)
                    if _coconut_match_set_name_window is not _coconut_sentinel:  #199 (line in Coconut source)
                        window = _coconut_match_set_name_window  #199 (line in Coconut source)
                    if _coconut_match_set_name_frames is not _coconut_sentinel:  #199 (line in Coconut source)
                        frames = _coconut_match_set_name_frames  #199 (line in Coconut source)
                    if _coconut_match_set_name_more is not _coconut_sentinel:  #199 (line in Coconut source)
                        more = _coconut_match_set_name_more  #199 (line in Coconut source)

            if _coconut_match_check_0:  #199 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(step, _Input(inp.buf + more, inp.base, False), pos, window, frames)  #200 (line in Coconut source)

        if not _coconut_match_check_0:  #201 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 6)) and (_coconut.isinstance(_coconut_match_args[5], Nothing)):  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_inp = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_frames = _coconut_sentinel  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                    step = _coconut_sentinel  #201 (line in Coconut source)
                    inp = _coconut_sentinel  #201 (line in Coconut source)
                    pos = _coconut_sentinel  #201 (line in Coconut source)
                    window = _coconut_sentinel  #201 (line in Coconut source)
                    frames = _coconut_sentinel  #201 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("step" not in _coconut_match_kwargs) and ("inp" not in _coconut_match_kwargs) and ("pos" not in _coconut_match_kwargs) and ("window" not in _coconut_match_kwargs) and ("frames" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_args[0]  #201 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_args[1]  #201 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_args[2]  #201 (line in Coconut source)
                    _coconut_match_set_name_window = _coconut_match_args[3]  #201 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_args[4]  #201 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[5]  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Nothing):  #201 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  #201 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_0 = True  #201 (line in Coconut source)
                if _coconut_match_check_0:  #201 (line in Coconut source)
                    if _coconut_match_set_name_step is not _coconut_sentinel:  #201 (line in Coconut source)
                        step = _coconut_match_set_name_step  #201 (line in Coconut source)
                    if _coconut_match_set_name_inp is not _coconut_sentinel:  #201 (line in Coconut source)
                        inp = _coconut_match_set_name_inp  #201 (line in Coconut source)
                    if _coconut_match_set_name_pos is not _coconut_sentinel:  #201 (line in Coconut source)
                        pos = _coconut_match_set_name_pos  #201 (line in Coconut source)
                    if _coconut_match_set_name_window is not _coconut_sentinel:  #201 (line in Coconut source)
                        window = _coconut_match_set_name_window  #201 (line in Coconut source)
                    if _coconut_match_set_name_frames is not _coconut_sentinel:  #201 (line in Coconut source)
                        frames = _coconut_match_set_name_frames  #201 (line in Coconut source)

            if _coconut_match_check_0:  #201 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(step, _Input(inp.buf, inp.base, True), pos, window, frames)  #202 (line in Coconut source)



        if _coconut_match_check_0 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resume:', _coconut_match_args)  #197 (line in Coconut source)




@_coconut_tco  #205 (line in Coconut source)
def _succeed(x: T.Any, inp: _Input, pos: int, window: T.Any, frames: T.Any) -> Decoder:  #205 (line in Coconut source)
    while True:  #205 (line in Coconut source)
        _coconut_case_match_to_3 = frames  #206 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #207 (line in Coconut source)
        _coconut_match_temp_23 = False  #207 (line in Coconut source)
        _coconut_match_set_name_start = _coconut_sentinel  #207 (line in Coconut source)
        _coconut_match_set_name_keep = _coconut_sentinel  #207 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #207 (line in Coconut source)
            start = _coconut_sentinel  #207 (line in Coconut source)
            keep = _coconut_sentinel  #207 (line in Coconut source)
            rest = _coconut_sentinel  #207 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #207 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #207 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_case_match_to_3[0]  #207 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #207 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_24, _Back):  #207 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, _Back, '_Back', 2)  #207 (line in Coconut source)
                if _coconut_match_temp_25 is not None:  #207 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_25[0]  #207 (line in Coconut source)
                    _coconut_match_set_name_keep = _coconut_match_temp_25[1]  #207 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #207 (line in Coconut source)
        if _coconut_case_match_check_3:  #207 (line in Coconut source)
            if _coconut_match_set_name_start is not _coconut_sentinel:  #207 (line in Coconut source)
                start = _coconut_match_set_name_start  #207 (line in Coconut source)
            if _coconut_match_set_name_keep is not _coconut_sentinel:  #207 (line in Coconut source)
                keep = _coconut_match_set_name_keep  #207 (line in Coconut source)
            if _coconut_match_set_name_rest is not _coconut_sentinel:  #207 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #207 (line in Coconut source)
        if _coconut_case_match_check_3 and (_coconut_match_temp_23):  #207 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Back(start, keep), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #207 (line in Coconut source)
            try:  #208 (line in Coconut source)
                _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #208 (line in Coconut source)
            except _coconut.NameError:  #208 (line in Coconut source)
                _coconut_tre_check_0 = False  #208 (line in Coconut source)
            if _coconut_tre_check_0:  #208 (line in Coconut source)
                (x, inp, pos, window, frames,) = (x, inp, pos if keep(x) else start, window, rest,)  #208 (line in Coconut source)
                continue  #208 (line in Coconut source)
            else:  #208 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, inp, pos if keep(x) else start, window, rest)  #208 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #209 (line in Coconut source)
            _coconut_match_temp_26 = False  #209 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #209 (line in Coconut source)
                rest = _coconut_sentinel  #209 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #209 (line in Coconut source)
                _coconut_match_temp_26 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #209 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_case_match_to_3[0]  #209 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _EndIsolate):  #209 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, _EndIsolate, '_EndIsolate', 1)  #209 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #209 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #209 (line in Coconut source)
            if _coconut_case_match_check_3:  #209 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #209 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #209 (line in Coconut source)
            if _coconut_case_match_check_3 and not (pos < window[1]):  #209 (line in Coconut source)
                _coconut_case_match_check_3 = False  #209 (line in Coconut source)
            if _coconut_case_match_check_3 and (_coconut_match_temp_26):  #209 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_EndIsolate(_), rest) if pos < window[1]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #209 (line in Coconut source)
                if TYPE_CHECKING:  #209 (line in Coconut source)
                    assert pos < window[1]  #209 (line in Coconut source)
                return _coconut_tail_call_of(_give_up)(_isolate_error(pos - window[0], window[1] - window[0]), inp, pos, rest)  #210 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #211 (line in Coconut source)
            _coconut_match_temp_29 = False  #211 (line in Coconut source)
            _coconut_match_set_name_outside = _coconut_sentinel  #211 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #211 (line in Coconut source)
                outside = _coconut_sentinel  #211 (line in Coconut source)
                rest = _coconut_sentinel  #211 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #211 (line in Coconut source)
                _coconut_match_temp_29 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #211 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_case_match_to_3[0]  #211 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _EndIsolate):  #211 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, _EndIsolate, '_EndIsolate', 1)  #211 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_outside = _coconut_match_temp_31[0]  #211 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_case_match_check_3:  #211 (line in Coconut source)
                if _coconut_match_set_name_outside is not _coconut_sentinel:  #211 (line in Coconut source)
                    outside = _coconut_match_set_name_outside  #211 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #211 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #211 (line in Coconut source)
            if _coconut_case_match_check_3 and (_coconut_match_temp_29):  #211 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_EndIsolate(outside), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #211 (line in Coconut source)
                try:  #212 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #212 (line in Coconut source)
                except _coconut.NameError:  #212 (line in Coconut source)
                    _coconut_tre_check_0 = False  #212 (line in Coconut source)
                if _coconut_tre_check_0:  #212 (line in Coconut source)
                    (x, inp, pos, window, frames,) = (x, inp, pos, outside, rest,)  #212 (line in Coconut source)
                    continue  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(x, inp, pos, outside, rest)  #212 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #213 (line in Coconut source)
            if not TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence)) else -1  #213 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #213 (line in Coconut source)
                _coconut_match_temp_32 = False  #213 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #213 (line in Coconut source)
                if TYPE_CHECKING:  #213 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #213 (line in Coconut source)
                    rest = _coconut_sentinel  #213 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #213 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #213 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #213 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #213 (line in Coconut source)
                if _coconut_case_match_check_3:  #213 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #213 (line in Coconut source)
                    if not _coconut_case_match_check_3:  #213 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_case_match_to_3[0]  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_33, _Or):  #213 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, _Or, '_Or', 3)  #213 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #213 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #213 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #213 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_case_match_to_3[0]  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_35, _Named):  #213 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_35, _Named, '_Named', 1)  #213 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #213 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #213 (line in Coconut source)


                if _coconut_case_match_check_3:  #213 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #213 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #213 (line in Coconut source)
                if _coconut_case_match_check_3 and (_coconut_match_temp_32):  #213 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(_, _, _) | _Named(_), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #213 (line in Coconut source)
                try:  #214 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #214 (line in Coconut source)
                except _coconut.NameError:  #214 (line in Coconut source)
                    _coconut_tre_check_0 = False  #214 (line in Coconut source)
                if _coconut_tre_check_0:  #214 (line in Coconut source)
                    (x, inp, pos, window, frames,) = (x, inp, pos, window, rest,)  #214 (line in Coconut source)
                    continue  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(x, inp, pos, window, rest)  #214 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #215 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #215 (line in Coconut source)
                _coconut_match_temp_37 = False  #215 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #215 (line in Coconut source)
                    func = _coconut_sentinel  #215 (line in Coconut source)
                    rest = _coconut_sentinel  #215 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #215 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #215 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_case_match_to_3[0]  #215 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #215 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #215 (line in Coconut source)
                if _coconut_case_match_check_3:  #215 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #215 (line in Coconut source)
                        func = _coconut_match_set_name_func  #215 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #215 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #215 (line in Coconut source)
                if _coconut_case_match_check_3 and (_coconut_match_temp_37):  #215 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (func, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #215 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asGet(func(x)), inp, pos, window, rest)  #216 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #217 (line in Coconut source)
            return Done(inp.buf[pos - inp.base:], pos, x)  #218 (line in Coconut source)
        return None  #205 (line in Coconut source)

_coconut_recursive_func_2 = _succeed  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #205 (line in Coconut source)


def _isolate_error(used: int, size: int) -> str:  #221 (line in Coconut source)
    return "isolate: the decoder consumed {_coconut_format_0} bytes which is less than the expected {_coconut_format_1} bytes".format(_coconut_format_0=(used), _coconut_format_1=(size))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isolate_error)  #221 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _give_up(msg: str, inp: _Input, pos: int, frames: T.Any) -> Decoder:  #225 (line in Coconut source)
    while True:  #225 (line in Coconut source)
        _coconut_case_match_to_4 = frames  #226 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_match_temp_38 = False  #227 (line in Coconut source)
        _coconut_match_set_name_second = _coconut_sentinel  #227 (line in Coconut source)
        _coconut_match_set_name_start = _coconut_sentinel  #227 (line in Coconut source)
        _coconut_match_set_name_window = _coconut_sentinel  #227 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #227 (line in Coconut source)
        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #227 (line in Coconut source)
            second = _coconut_sentinel  #227 (line in Coconut source)
            start = _coconut_sentinel  #227 (line in Coconut source)
            window = _coconut_sentinel  #227 (line in Coconut source)
            rest = _coconut_sentinel  #227 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_4, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #227 (line in Coconut source)
            _coconut_match_temp_38 = _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)  #227 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_4[0]  #227 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #227 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_39, _Or):  #227 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, _Or, '_Or', 3)  #227 (line in Coconut source)
                if _coconut_match_temp_40 is not None:  #227 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_40[0]  #227 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_40[1]  #227 (line in Coconut source)
                    _coconut_match_set_name_window = _coconut_match_temp_40[2]  #227 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #227 (line in Coconut source)
        if _coconut_case_match_check_4:  #227 (line in Coconut source)
            if _coconut_match_set_name_second is not _coconut_sentinel:  #227 (line in Coconut source)
                second = _coconut_match_set_name_second  #227 (line in Coconut source)
            if _coconut_match_set_name_start is not _coconut_sentinel:  #227 (line in Coconut source)
                start = _coconut_match_set_name_start  #227 (line in Coconut source)
            if _coconut_match_set_name_window is not _coconut_sentinel:  #227 (line in Coconut source)
                window = _coconut_match_set_name_window  #227 (line in Coconut source)
            if _coconut_match_set_name_rest is not _coconut_sentinel:  #227 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #227 (line in Coconut source)
        if _coconut_case_match_check_4 and (_coconut_match_temp_38):  #227 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(second, start, window), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #227 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #227 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asGet(second), inp, start, window, rest)  #228 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #229 (line in Coconut source)
            if not TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_4) if (_coconut.isinstance(_coconut_case_match_to_4, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence)) else -1  #229 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #229 (line in Coconut source)
                _coconut_match_temp_41 = False  #229 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #229 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #229 (line in Coconut source)
                if TYPE_CHECKING:  #229 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #229 (line in Coconut source)
                    name = _coconut_sentinel  #229 (line in Coconut source)
                    rest = _coconut_sentinel  #229 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #229 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)  #229 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_case_match_to_4[0]  #229 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, _Named):  #229 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, _Named, '_Named', 1)  #229 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_43[0]  #229 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #229 (line in Coconut source)
                if _coconut_case_match_check_4:  #229 (line in Coconut source)
                    if _coconut_match_set_name_name is not _coconut_sentinel:  #229 (line in Coconut source)
                        name = _coconut_match_set_name_name  #229 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #229 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #229 (line in Coconut source)
                if _coconut_case_match_check_4 and (_coconut_match_temp_41):  #229 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Named(name), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #229 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #229 (line in Coconut source)
                try:  #230 (line in Coconut source)
                    _coconut_tre_check_0 = _give_up is _coconut_recursive_func_3  #230 (line in Coconut source)
                except _coconut.NameError:  #230 (line in Coconut source)
                    _coconut_tre_check_0 = False  #230 (line in Coconut source)
                if _coconut_tre_check_0:  #230 (line in Coconut source)
                    (msg, inp, pos, frames,) = (msg + "\n" + name, inp, pos, rest,)  #230 (line in Coconut source)
                    continue  #230 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    return _coconut_tail_call_of(_give_up)(msg + "\n" + name, inp, pos, rest)  #230 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #231 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #231 (line in Coconut source)
                _coconut_match_temp_44 = False  #231 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #231 (line in Coconut source)
                if TYPE_CHECKING:  #231 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #231 (line in Coconut source)
                    rest = _coconut_sentinel  #231 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #231 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)  #231 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #231 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #231 (line in Coconut source)
                if _coconut_case_match_check_4:  #231 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #231 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #231 (line in Coconut source)
                if _coconut_case_match_check_4 and (_coconut_match_temp_44):  #231 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #231 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #231 (line in Coconut source)
                try:  #232 (line in Coconut source)
                    _coconut_tre_check_0 = _give_up is _coconut_recursive_func_3  #232 (line in Coconut source)
                except _coconut.NameError:  #232 (line in Coconut source)
                    _coconut_tre_check_0 = False  #232 (line in Coconut source)
                if _coconut_tre_check_0:  #232 (line in Coconut source)
                    (msg, inp, pos, frames,) = (msg, inp, pos, rest,)  #232 (line in Coconut source)
                    continue  #232 (line in Coconut source)
                else:  #232 (line in Coconut source)
                    return _coconut_tail_call_of(_give_up)(msg, inp, pos, rest)  #232 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #233 (line in Coconut source)
            return Fail(inp.buf[pos - inp.base:], pos, msg)  #234 (line in Coconut source)
        return None  #225 (line in Coconut source)

_coconut_recursive_func_3 = _give_up  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give_up)  #225 (line in Coconut source)


_nullGet: Get[None] = Get(_Return(None))  #237 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)


# Running decoders:


@_coconut_tco  #243 (line in Coconut source)
def _start(m: Get[T.Any], bs: bytes, offset: int, done: bool) -> Decoder:  #243 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asGet(m), _Input(bs, offset, done), offset, (offset, None), ())  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #243 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _finished(decoder: Decoder) -> (_coconut.typing.Tuple[bytes, int, T.Any]):  #247 (line in Coconut source)
    _coconut_case_match_to_5 = decoder  #248 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #249 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #249 (line in Coconut source)
    _coconut_match_set_name_offset = _coconut_sentinel  #249 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #249 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #249 (line in Coconut source)
        rest = _coconut_sentinel  #249 (line in Coconut source)
        offset = _coconut_sentinel  #249 (line in Coconut source)
        x = _coconut_sentinel  #249 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Done):  #249 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_5, Done, 'Done', 3)  #249 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #249 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_45[0]  #249 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut_match_temp_45[1]  #249 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_45[2]  #249 (line in Coconut source)
            _coconut_case_match_check_5 = True  #249 (line in Coconut source)
    if _coconut_case_match_check_5:  #249 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #249 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #249 (line in Coconut source)
        if _coconut_match_set_name_offset is not _coconut_sentinel:  #249 (line in Coconut source)
            offset = _coconut_match_set_name_offset  #249 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #249 (line in Coconut source)
            x = _coconut_match_set_name_x  #249 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #249 (line in Coconut source)
        return (rest, offset, x)  #249 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #250 (line in Coconut source)
        _coconut_match_set_name_offset = _coconut_sentinel  #250 (line in Coconut source)
        _coconut_match_set_name_msg = _coconut_sentinel  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #250 (line in Coconut source)
            offset = _coconut_sentinel  #250 (line in Coconut source)
            msg = _coconut_sentinel  #250 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Fail):  #250 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_5, Fail, 'Fail', 3)  #250 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #250 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_match_temp_46[1]  #250 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_46[2]  #250 (line in Coconut source)
                _coconut_case_match_check_5 = True  #250 (line in Coconut source)
        if _coconut_case_match_check_5:  #250 (line in Coconut source)
            if _coconut_match_set_name_offset is not _coconut_sentinel:  #250 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #250 (line in Coconut source)
            if _coconut_match_set_name_msg is not _coconut_sentinel:  #250 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #250 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #250 (line in Coconut source)
            return _coconut_tail_call_of(error)("Data.Binary.Get.runGet at position {_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(offset), _coconut_format_1=(msg)))  #250 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #251 (line in Coconut source)
        if TYPE_CHECKING:  #251 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #251 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Partial):  #251 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_5, Partial, 'Partial', 1)  #251 (line in Coconut source)
            if _coconut_match_temp_47 is not None:  #251 (line in Coconut source)
                _coconut_case_match_check_5 = True  #251 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #251 (line in Coconut source)
            return _coconut_tail_call_of(error)("Data.Binary.Get: a finished decoder needed more input")  #251 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #248 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Done) or _coconut.isinstance(_coconut_case_match_to_5, Fail) or _coconut.isinstance(_coconut_case_match_to_5, Partial):  #248 (line in Coconut source)
                _coconut.match_already_handled()  #248 (line in Coconut source)
            else:  #248 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #248 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #248 (line in Coconut source)

    raise _coconut_MatchError('match decoder:', _coconut_case_match_to_5)  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #247 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #254 (line in Coconut source)

def runGet(m: Get[_coconut_typevar_A_1], bs: bytes) -> _coconut_typevar_A_1:  #254 (line in Coconut source)
    """
    runGet :: Get a -> ByteString -> a
    -- raises an ErrorCall if m fails
    """  #258 (line in Coconut source)
    return _finished(_start(m, bs, 0, True))[2]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGet)  #254 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def runGetOrFail(m: Get[_coconut_typevar_A_2], bs: bytes) -> Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, _coconut_typevar_A_2])]:  #262 (line in Coconut source)
    """
    runGetOrFail :: Get a -> ByteString -> Either (ByteString, ByteOffset, String) (ByteString, ByteOffset, a)
    -- the unused input, how much was used, and the error or the result
    """  #266 (line in Coconut source)
    _coconut_case_match_to_6 = _start(m, bs, 0, True)  #267 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #268 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #268 (line in Coconut source)
    _coconut_match_set_name_offset = _coconut_sentinel  #268 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #268 (line in Coconut source)
    if TYPE_CHECKING:  #268 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #268 (line in Coconut source)
        rest = _coconut_sentinel  #268 (line in Coconut source)
        offset = _coconut_sentinel  #268 (line in Coconut source)
        x = _coconut_sentinel  #268 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Done):  #268 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_6, Done, 'Done', 3)  #268 (line in Coconut source)
        if _coconut_match_temp_48 is not None:  #268 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_48[0]  #268 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut_match_temp_48[1]  #268 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_48[2]  #268 (line in Coconut source)
            _coconut_case_match_check_6 = True  #268 (line in Coconut source)
    if _coconut_case_match_check_6:  #268 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #268 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #268 (line in Coconut source)
        if _coconut_match_set_name_offset is not _coconut_sentinel:  #268 (line in Coconut source)
            offset = _coconut_match_set_name_offset  #268 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #268 (line in Coconut source)
            x = _coconut_match_set_name_x  #268 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #268 (line in Coconut source)
        return _coconut_tail_call_of(Right)((rest, offset, x))  #268 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #269 (line in Coconut source)
        _coconut_match_set_name_unused = _coconut_sentinel  #269 (line in Coconut source)
        _coconut_match_set_name_end = _coconut_sentinel  #269 (line in Coconut source)
        _coconut_match_set_name_msg = _coconut_sentinel  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #269 (line in Coconut source)
            unused = _coconut_sentinel  #269 (line in Coconut source)
            end = _coconut_sentinel  #269 (line in Coconut source)
            msg = _coconut_sentinel  #269 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Fail):  #269 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_6, Fail, 'Fail', 3)  #269 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #269 (line in Coconut source)
                _coconut_match_set_name_unused = _coconut_match_temp_49[0]  #269 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_49[1]  #269 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_49[2]  #269 (line in Coconut source)
                _coconut_case_match_check_6 = True  #269 (line in Coconut source)
        if _coconut_case_match_check_6:  #269 (line in Coconut source)
            if _coconut_match_set_name_unused is not _coconut_sentinel:  #269 (line in Coconut source)
                unused = _coconut_match_set_name_unused  #269 (line in Coconut source)
            if _coconut_match_set_name_end is not _coconut_sentinel:  #269 (line in Coconut source)
                end = _coconut_match_set_name_end  #269 (line in Coconut source)
            if _coconut_match_set_name_msg is not _coconut_sentinel:  #269 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #269 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #269 (line in Coconut source)
            return _coconut_tail_call_of(Left)((unused, end, msg))  #269 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #270 (line in Coconut source)
        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #270 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Partial):  #270 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_case_match_to_6, Partial, 'Partial', 1)  #270 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #270 (line in Coconut source)
                _coconut_case_match_check_6 = True  #270 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #270 (line in Coconut source)
            return _coconut_tail_call_of(error)("Data.Binary.Get: a finished decoder needed more input")  #270 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #267 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Done) or _coconut.isinstance(_coconut_case_match_to_6, Fail) or _coconut.isinstance(_coconut_case_match_to_6, Partial):  #267 (line in Coconut source)
                _coconut.match_already_handled()  #267 (line in Coconut source)
            else:  #267 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #267 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #267 (line in Coconut source)

    raise _coconut_MatchError('match _start(m, bs, 0, True):', _coconut_case_match_to_6)  #267 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetOrFail)  #262 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #273 (line in Coconut source)

def runGetState(m: Get[_coconut_typevar_A_3], bs: bytes, offset: int) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes, int]):  #273 (line in Coconut source)
    """
    runGetState :: Get a -> ByteString -> ByteOffset -> (a, ByteString, ByteOffset)
    """  #276 (line in Coconut source)
    _coconut_where_rest_0, _coconut_where_end_0, _coconut_where_x_0 = _finished(_start(m, bs, offset, True))  #278 (line in Coconut source)


    return (_coconut_where_x_0, _coconut_where_rest_0, _coconut_where_end_0)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetState)  #273 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def runGetIncremental(m: Get[T.Any]) -> Decoder:  #281 (line in Coconut source)
    """
    runGetIncremental :: Get a -> Decoder a
    -- a decoder to give input to with pushChunk and pushEndOfInput
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_start)(m, b"", 0, False)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGetIncremental)  #281 (line in Coconut source)


if TYPE_CHECKING:  #289 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    def pushChunk(decoder: Decoder, bs: bytes) -> Decoder:  #289 (line in Coconut source)
        """
    pushChunk :: Decoder a -> ByteString -> Decoder a
    """  #289 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #289 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(decoder: Decoder, bs: bytes) -> None:  #289 (line in Coconut source)
        if _coconut.isinstance(decoder, Partial) or _coconut.isinstance(decoder, Done) or _coconut.isinstance(decoder, Fail):  #289 (line in Coconut source)
            pass  #289 (line in Coconut source)
        else:  #289 (line in Coconut source)
            _coconut.match_must_be_total(decoder)  #289 (line in Coconut source)

else:  #289 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    @_coconut_match_params('1 decoder, bs', {"decoder": 'Decoder', "bs": 'bytes', "return": 'Decoder'})  #292 (line in Coconut source)
    def pushChunk(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #289 (line in Coconut source)
        """
    pushChunk :: Decoder a -> ByteString -> Decoder a
    """  #289 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #289 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #289 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #289 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #289 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #289 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #289 (line in Coconut source)
        if not _coconut_match_check_1:  #294 (line in Coconut source)
            if not TYPE_CHECKING:  #294 (line in Coconut source)
                _coconut_case_fact_2 = (1 <= _coconut_match_args_len <= 2)  #294 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], Partial)):  #294 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #294 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_sentinel  #294 (line in Coconut source)
                if TYPE_CHECKING:  #294 (line in Coconut source)
                    resume = _coconut_sentinel  #294 (line in Coconut source)
                    bs = _coconut_sentinel  #294 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0]  #294 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #294 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Partial):  #294 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_51, Partial, 'Partial', 1)  #294 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_52  #294 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #294 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_53[0]  #294 (line in Coconut source)
                            if not _coconut_match_kwargs:  #294 (line in Coconut source)
                                _coconut_match_check_1 = True  #294 (line in Coconut source)
                if _coconut_match_check_1:  #294 (line in Coconut source)
                    if _coconut_match_set_name_resume is not _coconut_sentinel:  #294 (line in Coconut source)
                        resume = _coconut_match_set_name_resume  #294 (line in Coconut source)
                    if _coconut_match_set_name_bs is not _coconut_sentinel:  #294 (line in Coconut source)
                        bs = _coconut_match_set_name_bs  #294 (line in Coconut source)

            if _coconut_match_check_1:  #294 (line in Coconut source)

                    return _coconut_tail_call_of(resume)(Just(bs))  #294 (line in Coconut source)

        if not _coconut_match_check_1:  #295 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], Done)):  #295 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_sentinel  #295 (line in Coconut source)
                if TYPE_CHECKING:  #295 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #295 (line in Coconut source)
                    rest = _coconut_sentinel  #295 (line in Coconut source)
                    offset = _coconut_sentinel  #295 (line in Coconut source)
                    x = _coconut_sentinel  #295 (line in Coconut source)
                    bs = _coconut_sentinel  #295 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #295 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #295 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Done):  #295 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_54, Done, 'Done', 3)  #295 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_55  #295 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #295 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_56[0]  #295 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_match_temp_56[1]  #295 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_56[2]  #295 (line in Coconut source)
                            if not _coconut_match_kwargs:  #295 (line in Coconut source)
                                _coconut_match_check_1 = True  #295 (line in Coconut source)
                if _coconut_match_check_1:  #295 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #295 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #295 (line in Coconut source)
                    if _coconut_match_set_name_offset is not _coconut_sentinel:  #295 (line in Coconut source)
                        offset = _coconut_match_set_name_offset  #295 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #295 (line in Coconut source)
                        x = _coconut_match_set_name_x  #295 (line in Coconut source)
                    if _coconut_match_set_name_bs is not _coconut_sentinel:  #295 (line in Coconut source)
                        bs = _coconut_match_set_name_bs  #295 (line in Coconut source)

            if _coconut_match_check_1:  #295 (line in Coconut source)

                    return Done(rest + bs, offset, x)  #295 (line in Coconut source)

        if not _coconut_match_check_1:  #296 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], Fail)):  #296 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
                _coconut_match_set_name_unused = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_sentinel  #296 (line in Coconut source)
                if TYPE_CHECKING:  #296 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #296 (line in Coconut source)
                    unused = _coconut_sentinel  #296 (line in Coconut source)
                    end = _coconut_sentinel  #296 (line in Coconut source)
                    msg = _coconut_sentinel  #296 (line in Coconut source)
                    bs = _coconut_sentinel  #296 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #296 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #296 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, Fail):  #296 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_57, Fail, 'Fail', 3)  #296 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_58  #296 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #296 (line in Coconut source)
                            _coconut_match_set_name_unused = _coconut_match_temp_59[0]  #296 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_59[1]  #296 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_59[2]  #296 (line in Coconut source)
                            if not _coconut_match_kwargs:  #296 (line in Coconut source)
                                _coconut_match_check_1 = True  #296 (line in Coconut source)
                if _coconut_match_check_1:  #296 (line in Coconut source)
                    if _coconut_match_set_name_unused is not _coconut_sentinel:  #296 (line in Coconut source)
                        unused = _coconut_match_set_name_unused  #296 (line in Coconut source)
                    if _coconut_match_set_name_end is not _coconut_sentinel:  #296 (line in Coconut source)
                        end = _coconut_match_set_name_end  #296 (line in Coconut source)
                    if _coconut_match_set_name_msg is not _coconut_sentinel:  #296 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #296 (line in Coconut source)
                    if _coconut_match_set_name_bs is not _coconut_sentinel:  #296 (line in Coconut source)
                        bs = _coconut_match_set_name_bs  #296 (line in Coconut source)

            if _coconut_match_check_1:  #296 (line in Coconut source)

                    return Fail(unused + bs, end, msg)  #296 (line in Coconut source)



        if _coconut_match_check_1 is False:  #289 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pushChunk:', _coconut_match_args)  #289 (line in Coconut source)




@_coconut_tco  #299 (line in Coconut source)
def pushChunks(decoder: Decoder, chunks: _coconut.typing.Union[bytes, _coconut.typing.Iterable[bytes]]) -> Decoder:  #299 (line in Coconut source)
    """
    pushChunks :: Decoder a -> LazyByteString -> Decoder a
    -- takes a ByteString or an iterable of chunks
    """  #303 (line in Coconut source)
    if (isinstance)(chunks, bytes):  #304 (line in Coconut source)
        return _coconut_tail_call_of(pushChunk)(decoder, chunks)  #304 (line in Coconut source)
    return reduce(pushChunk, chunks, decoder)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushChunks)  #299 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def pushEndOfInput(decoder: Decoder) -> Decoder:  #307 (line in Coconut source)
        """
    pushEndOfInput :: Decoder a -> Decoder a
    """  #307 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #307 (line in Coconut source)
else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('0 decoder', {"decoder": 'Decoder', "return": 'Decoder'})  #310 (line in Coconut source)
    def pushEndOfInput(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)
        """
    pushEndOfInput :: Decoder a -> Decoder a
    """  #307 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #307 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #307 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #307 (line in Coconut source)
        if TYPE_CHECKING:  #307 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #307 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #307 (line in Coconut source)
        if not _coconut_match_check_2:  #312 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Partial)):  #312 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #312 (line in Coconut source)
                if TYPE_CHECKING:  #312 (line in Coconut source)
                    resume = _coconut_sentinel  #312 (line in Coconut source)
                if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #312 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Partial):  #312 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, Partial, 'Partial', 1)  #312 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #312 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_61[0]  #312 (line in Coconut source)
                            if not _coconut_match_kwargs:  #312 (line in Coconut source)
                                _coconut_match_check_2 = True  #312 (line in Coconut source)
                if _coconut_match_check_2:  #312 (line in Coconut source)
                    if _coconut_match_set_name_resume is not _coconut_sentinel:  #312 (line in Coconut source)
                        resume = _coconut_match_set_name_resume  #312 (line in Coconut source)

            if _coconut_match_check_2:  #312 (line in Coconut source)

                    return _coconut_tail_call_of(resume)(nothing)  #312 (line in Coconut source)

        if not _coconut_match_check_2:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #313 (line in Coconut source)
            _coconut_match_set_name_decoder = _coconut_sentinel  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #313 (line in Coconut source)
                decoder = _coconut_sentinel  #313 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("decoder" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("decoder")  #313 (line in Coconut source)
                _coconut_match_set_name_decoder = _coconut_match_temp_62  #313 (line in Coconut source)
                if not _coconut_match_kwargs:  #313 (line in Coconut source)
                    _coconut_match_check_2 = True  #313 (line in Coconut source)
            if _coconut_match_check_2:  #313 (line in Coconut source)
                if _coconut_match_set_name_decoder is not _coconut_sentinel:  #313 (line in Coconut source)
                    decoder = _coconut_match_set_name_decoder  #313 (line in Coconut source)

            if _coconut_match_check_2:  #313 (line in Coconut source)

                    return decoder  #313 (line in Coconut source)


# Reading bytes:



        if _coconut_match_check_2 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pushEndOfInput:', _coconut_match_args)  #307 (line in Coconut source)




@_coconut_tco  #319 (line in Coconut source)
def _take(n: int, buf: bytes, start: int, end: int, done: bool) -> T.Any:  #319 (line in Coconut source)
    if start + n <= end:  #320 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:start + n], start + n))  #320 (line in Coconut source)
    return None  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take)  #319 (line in Coconut source)


def getByteString(n: int) -> Get[bytes]:  #323 (line in Coconut source)
    """
    getByteString :: Int -> Get ByteString
    -- the next n bytes; fails if there aren't that many
    """  #327 (line in Coconut source)
    return Get(_Read(_coconut_partial(_take, max(n, 0))))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getByteString)  #323 (line in Coconut source)


getLazyByteString = getByteString  #331 (line in Coconut source)
getBytes = getByteString  #332 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def skip(n: int) -> Get[Unit]:  #335 (line in Coconut source)
    """
    skip :: Int -> Get ()
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(getByteString(n).__fmap__)(const(()))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip)  #335 (line in Coconut source)


def _take_to_nul(buf: bytes, start: int, end: int, done: bool) -> T.Any:  #342 (line in Coconut source)
    _coconut_where_nul_0 = buf.find(b"\0", start, end)  #344 (line in Coconut source)


#: getLazyByteStringNul :: Get ByteString
#: -- the bytes before the next NUL byte, which is also read
    return Right((buf[start:_coconut_where_nul_0], _coconut_where_nul_0 + 1)) if _coconut_where_nul_0 >= 0 else None  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_to_nul)  #342 (line in Coconut source)


getLazyByteStringNul: Get[bytes] = Get(_Read(_take_to_nul))  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #349 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _take_rest(buf: bytes, start: int, end: int, done: bool) -> T.Any:  #352 (line in Coconut source)
    if done:  #353 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:end], end))  #353 (line in Coconut source)
    return None  #353 (line in Coconut source)


#: getRemainingLazyByteString :: Get ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_rest)  #352 (line in Coconut source)


getRemainingLazyByteString: Get[bytes] = Get(_Read(_take_rest))  #357 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #357 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _count_rest(buf: bytes, start: int, end: int, done: bool) -> T.Any:  #360 (line in Coconut source)
    if done:  #361 (line in Coconut source)
        return _coconut_tail_call_of(Right)((end - start, start))  #361 (line in Coconut source)
    return None  #361 (line in Coconut source)


#: remaining :: Get Int64
#: -- how many bytes are left (which has to read all of the input)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count_rest)  #360 (line in Coconut source)


remaining: Get[int] = Get(_Read(_count_rest))  #366 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #366 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _at_end(buf: bytes, start: int, end: int, done: bool) -> T.Any:  #369 (line in Coconut source)
    if start < end or done:  #370 (line in Coconut source)
        return _coconut_tail_call_of(Right)((start == end, start))  #370 (line in Coconut source)
    return None  #370 (line in Coconut source)


#: isEmpty :: Get Bool
#: -- whether all of the input has been read
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_end)  #369 (line in Coconut source)


isEmpty: Get[bool] = Get(_Read(_at_end))  #375 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #375 (line in Coconut source)

#: bytesRead :: Get Int64
#: -- how many bytes have been read (since the start of the nearest isolate)
bytesRead: Get[int] = Get(_BytesRead())  #379 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #379 (line in Coconut source)


# Combinators:


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #385 (line in Coconut source)

def isolate(n: int, m: Get[_coconut_typevar_A_4]) -> Get[_coconut_typevar_A_4]:  #385 (line in Coconut source)
    """
    isolate :: Int -> Get a -> Get a
    -- runs m on just the next n bytes, and fails if it doesn't use them all
    """  #389 (line in Coconut source)
    return Get(_Isolate(n, m) if n >= 0 else _Fail("isolate: negative size"))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isolate)  #385 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #393 (line in Coconut source)

def lookAhead(m: Get[_coconut_typevar_A_5]) -> Get[_coconut_typevar_A_5]:  #393 (line in Coconut source)
    """
    lookAhead :: Get a -> Get a
    -- runs m without consuming its input
    """  #397 (line in Coconut source)
    return Get(_LookAhead(m, const(False)))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #393 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #401 (line in Coconut source)

def lookAheadM(m: Get[Maybe[_coconut_typevar_A_6]]) -> Get[Maybe[_coconut_typevar_A_6]]:  #401 (line in Coconut source)
    """
    lookAheadM :: Get (Maybe a) -> Get (Maybe a)
    -- runs m, and only consumes its input if it returns a Just
    """  #405 (line in Coconut source)
    return Get(_LookAhead(m, (_coconut_complex_partial(isinstance, {1: Just}, 2, ()))))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAheadM)  #401 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #409 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #409 (line in Coconut source)

def lookAheadE(m: Get[Either[_coconut_typevar_A_7, _coconut_typevar_B_3]]) -> Get[Either[_coconut_typevar_A_7, _coconut_typevar_B_3]]:  #409 (line in Coconut source)
    """
    lookAheadE :: Get (Either a b) -> Get (Either a b)
    -- runs m, and only consumes its input if it returns a Right
    """  #413 (line in Coconut source)
    return Get(_LookAhead(m, (_coconut_complex_partial(isinstance, {1: Right}, 2, ()))))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAheadE)  #409 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #417 (line in Coconut source)

def label(name: str, m: Get[_coconut_typevar_A_8]) -> Get[_coconut_typevar_A_8]:  #417 (line in Coconut source)
    """
    label :: String -> Get a -> Get a
    -- if m fails, adds name to the error message, on a line of its own
    """  #421 (line in Coconut source)
    return Get(_Label(name, m))  #422 (line in Coconut source)


# Decoding numbers (the results are Python ints and floats):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #417 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def _get_int(size: int, order: T.Literal["big", "little"], signed: bool) -> Get[int]:  #428 (line in Coconut source)
    return _coconut_tail_call_of(getByteString(size).__fmap__)(lambda bs: int.from_bytes(bs, order, signed=signed))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_int)  #428 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _get_float(fmt: str, size: int) -> Get[float]:  #432 (line in Coconut source)
    return _coconut_tail_call_of(getByteString(size).__fmap__)(_coconut_base_compose(_struct.Struct(fmt).unpack, (_coconut.operator.itemgetter((0)), 0, False)))  #433 (line in Coconut source)


#: getWord8 :: Get Word8
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_float)  #432 (line in Coconut source)


getWord8: Get[int] = _get_int(1, "big", False)  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)

#: getInt8 :: Get Int8
getInt8: Get[int] = _get_int(1, "big", True)  #440 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #440 (line in Coconut source)

#: getWord16be :: Get Word16
getWord16be: Get[int] = _get_int(2, "big", False)  #443 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #443 (line in Coconut source)

#: getWord32be :: Get Word32
getWord32be: Get[int] = _get_int(4, "big", False)  #446 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #446 (line in Coconut source)

#: getWord64be :: Get Word64
getWord64be: Get[int] = _get_int(8, "big", False)  #449 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #449 (line in Coconut source)

#: getInt16be :: Get Int16
getInt16be: Get[int] = _get_int(2, "big", True)  #452 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #452 (line in Coconut source)

#: getInt32be :: Get Int32
getInt32be: Get[int] = _get_int(4, "big", True)  #455 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #455 (line in Coconut source)

#: getInt64be :: Get Int64
getInt64be: Get[int] = _get_int(8, "big", True)  #458 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #458 (line in Coconut source)

#: getFloatbe :: Get Float
getFloatbe: Get[float] = _get_float(">f", 4)  #461 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #461 (line in Coconut source)

#: getDoublebe :: Get Double
getDoublebe: Get[float] = _get_float(">d", 8)  #464 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #464 (line in Coconut source)

#: getWord16le :: Get Word16
getWord16le: Get[int] = _get_int(2, "little", False)  #467 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #467 (line in Coconut source)

#: getWord32le :: Get Word32
getWord32le: Get[int] = _get_int(4, "little", False)  #470 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #470 (line in Coconut source)

#: getWord64le :: Get Word64
getWord64le: Get[int] = _get_int(8, "little", False)  #473 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #473 (line in Coconut source)

#: getInt16le :: Get Int16
getInt16le: Get[int] = _get_int(2, "little", True)  #476 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #476 (line in Coconut source)

#: getInt32le :: Get Int32
getInt32le: Get[int] = _get_int(4, "little", True)  #479 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #479 (line in Coconut source)

#: getInt64le :: Get Int64
getInt64le: Get[int] = _get_int(8, "little", True)  #482 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #482 (line in Coconut source)

#: getFloatle :: Get Float
getFloatle: Get[float] = _get_float("<f", 4)  #485 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #485 (line in Coconut source)

#: getDoublele :: Get Double
getDoublele: Get[float] = _get_float("<d", 8)  #488 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #488 (line in Coconut source)

#: getWord16host :: Get Word16
getWord16host: Get[int] = _get_int(2, _sys.byteorder, False)  #491 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #491 (line in Coconut source)

#: getWord32host :: Get Word32
getWord32host: Get[int] = _get_int(4, _sys.byteorder, False)  #494 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #494 (line in Coconut source)

#: getWord64host :: Get Word64
getWord64host: Get[int] = _get_int(8, _sys.byteorder, False)  #497 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #497 (line in Coconut source)

#: getInt16host :: Get Int16
getInt16host: Get[int] = _get_int(2, _sys.byteorder, True)  #500 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #500 (line in Coconut source)

#: getInt32host :: Get Int32
getInt32host: Get[int] = _get_int(4, _sys.byteorder, True)  #503 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #503 (line in Coconut source)

#: getInt64host :: Get Int64
getInt64host: Get[int] = _get_int(8, _sys.byteorder, True)  #506 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #506 (line in Coconut source)

#: getFloathost :: Get Float
getFloathost: Get[float] = _get_float("=f", 4)  #509 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #509 (line in Coconut source)

#: getDoublehost :: Get Double
getDoublehost: Get[float] = _get_float("=d", 8)  #512 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #512 (line in Coconut source)

getWordhost = getWord64host  #514 (line in Coconut source)
getInthost = getInt64host  #515 (line in Coconut source)


__all__ = ["Get", "asGet", "runGet", "runGetOrFail", "ByteOffset", "Decoder", "Fail", "Partial", "Done", "runGetIncremental", "pushChunk", "pushChunks", "pushEndOfInput", "runGetState", "skip", "isEmpty", "bytesRead", "isolate", "lookAhead", "lookAheadM", "lookAheadE", "label", "getByteString", "getLazyByteString", "getLazyByteStringNul", "getRemainingLazyByteString", "getBytes", "remaining", "getWord8", "getInt8", "getWordhost", "getInthost", "getWord16be", "getWord32be", "getWord64be", "getInt16be", "getInt32be", "getInt64be", "getFloatbe", "getDoublebe", "getWord16le", "getWord32le", "getWord64le", "getInt16le", "getInt32le", "getInt64le", "getFloatle", "getDoublele", "getWord16host", "getWord32host", "getWord64host", "getInt16host", "getInt32host", "getInt64host", "getFloathost", "getDoublehost"]  #518 (line in Coconut source)
