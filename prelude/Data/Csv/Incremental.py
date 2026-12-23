#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x74e2c28e

# Compiled with Coconut version 3.4.0-post_dev28
# This file was compiled from ../../../prelude-source/Data/Csv/Incremental.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Csv.Incremental (from the cassava package): reading CSV data that arrives
in pieces, wherever they're split, and writing it a record at a time.

    def total(parser, sofar=0):
        match parser:
            case Many(records, feed):
                return total(feed(socket.recv(4096)), sofar + salaries(records))
            case Done(records):
                return sofar + salaries(records)
            case Fail(_, message):
                raise ValueError(message)

    total(decode(Person, HasHeader()))

Give the next piece of the input, as a str or bytes, to feed, and an empty one
at the end. Every piece gives the records that it completed, as Eithers, since
one that can't be converted (a Left) doesn't stop the ones after it.

For writing, encodeRecord(x) and encodeNamedRecord(x) are Monoids to put
together with (<>), and then encode and encodeByName give the bytes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev28', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import io as _io  #24 (line in Coconut source)
import re as _re  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)

from prelude.base.builder import Rope  #28 (line in Coconut source)
from prelude.base.types import Either  #29 (line in Coconut source)
from prelude.base.types import Left  #29 (line in Coconut source)
from prelude.base.types import Right  #29 (line in Coconut source)
from prelude.Data.Csv import DecodeOptions  #30 (line in Coconut source)
from prelude.Data.Csv import EncodeOptions  #30 (line in Coconut source)
from prelude.Data.Csv import HasHeader  #30 (line in Coconut source)
from prelude.Data.Csv import Header  #30 (line in Coconut source)
from prelude.Data.Csv import HeaderOption  #30 (line in Coconut source)
from prelude.Data.Csv import NamedRecord  #30 (line in Coconut source)
from prelude.Data.Csv import NoHeader  #30 (line in Coconut source)
from prelude.Data.Csv import defaultDecodeOptions  #30 (line in Coconut source)
from prelude.Data.Csv import defaultEncodeOptions  #30 (line in Coconut source)
from prelude.Data.Csv import parseNamedRecord  #30 (line in Coconut source)
from prelude.Data.Csv import parseRecord  #30 (line in Coconut source)
from prelude.Data.Csv import _records  #30 (line in Coconut source)
from prelude.Data.Csv import _text  #30 (line in Coconut source)
import prelude.Data.Csv as _Csv  #45 (line in Coconut source)


# Decoding:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_HeaderParser: 'HeaderParser[_coconut.typing.Any]'  #51 (line in Coconut source)
class _coconut_union_HeaderParser(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
    """
    data HeaderParser a = FailH ByteString String | PartialH (ByteString -> HeaderParser a) | DoneH Header a
    -- reads a header: malformed data (with what wasn't read), a function to
    --  give the next piece of the input to, or the header and what's next
    """  #56 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_HeaderParser[_coconut.typing.Any]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HeaderParser[_coconut.typing.Any]]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('FailH', 'PartialH', 'DoneH')  #51 (line in Coconut source)

    if TYPE_CHECKING:  #61 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[FailH[_coconut_typevar_A_0], PartialH[_coconut_typevar_A_0], DoneH[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> HeaderParser[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #61 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[FailH[_coconut_typevar_A_0], PartialH[_coconut_typevar_A_0], DoneH[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
            if _coconut.isinstance(self, FailH) or _coconut.isinstance(self, PartialH) or _coconut.isinstance(self, DoneH):  #61 (line in Coconut source)
                pass  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                _coconut.match_must_be_total(self)  #61 (line in Coconut source)

    else:  #61 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #61 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #61 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #61 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
            if not _coconut_match_check_0:  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #63 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_sentinel  #63 (line in Coconut source)
                    rest = _coconut_sentinel  #63 (line in Coconut source)
                    msg = _coconut_sentinel  #63 (line in Coconut source)
                if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, FailH):  #63 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FailH and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, FailH, 'FailH', 2)  #63 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_1[1]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #63 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #63 (line in Coconut source)

                    return FailH(rest, msg)  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                    _coconut_match_set_name_feed = _coconut_sentinel  #64 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #64 (line in Coconut source)
                    feed = _coconut_sentinel  #64 (line in Coconut source)
                    func = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #64 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, PartialH):  #64 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PartialH and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, PartialH, 'PartialH', 1)  #64 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #64 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_feed = _coconut_match_temp_4[0]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    feed = _coconut_match_set_name_feed  #64 (line in Coconut source)
                    func = _coconut_match_set_name_func  #64 (line in Coconut source)

                    return PartialH(_coconut_base_compose(feed, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_sentinel  #65 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #65 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #65 (line in Coconut source)
                    names = _coconut_sentinel  #65 (line in Coconut source)
                    x = _coconut_sentinel  #65 (line in Coconut source)
                    func = _coconut_sentinel  #65 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #65 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, DoneH):  #65 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is DoneH and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, DoneH, 'DoneH', 2)  #65 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #65 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_names = _coconut_match_temp_7[0]  #65 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[1]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    names = _coconut_match_set_name_names  #65 (line in Coconut source)
                    x = _coconut_match_set_name_x  #65 (line in Coconut source)
                    func = _coconut_match_set_name_func  #65 (line in Coconut source)

                    return DoneH(names, func(x))  #65 (line in Coconut source)



            if _coconut_match_check_0 is False:  #61 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #61 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)
_coconut.class_named(_coconut_py_str('HeaderParser'))(_coconut_union_HeaderParser)  #51 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields_FailH(_coconut.typing.Tuple['bytes', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __match_args__ = ('rest', 'msg')  #57 (line in Coconut source)
        def __new__(cls, rest: 'bytes', msg: 'str') -> 'FailH[_coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def rest(self) -> 'bytes':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def msg(self) -> 'str':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields_FailH(_coconut.typing.NamedTuple("FailH", [("rest", 'bytes'), ("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class FailH(_coconut_union_HeaderParser[_coconut_typevar_A_0], _coconut_data_fields_FailH[_coconut_typevar_A_0], _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('rest', 'msg')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        rest: bytes  #57 (line in Coconut source)
        msg: str  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, msg,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'msg'))  #57 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_PartialH(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __match_args__ = ('feed',)  #58 (line in Coconut source)
        def __new__(cls, feed: '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]'):  #58 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def feed(self) -> '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_PartialH(_coconut.typing.NamedTuple("PartialH", [("feed", '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class PartialH(_coconut_union_HeaderParser[_coconut_typevar_A_0], _coconut_data_fields_PartialH[_coconut_typevar_A_0], _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('feed',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        feed: _coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (feed,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('feed',))  #58 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_DoneH(_coconut.typing.Tuple['Header', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('header', 'value')  #59 (line in Coconut source)
        def __new__(cls, header: 'Header', value: '_coconut_typevar_A_0'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def header(self) -> 'Header':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_DoneH(_coconut.typing.NamedTuple("DoneH", [("header", 'Header'), ("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class DoneH(_coconut_union_HeaderParser[_coconut_typevar_A_0], _coconut_data_fields_DoneH[_coconut_typevar_A_0], _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('header', 'value')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        header: Header  #59 (line in Coconut source)
        value: _coconut_typevar_A_0  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (header, value,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('header', 'value'))  #59 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    HeaderParser = _coconut.typing.Union[FailH[_coconut_typevar_A_0], PartialH[_coconut_typevar_A_0], DoneH[_coconut_typevar_A_0]]  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_HeaderParser.__union_variants__ = (FailH, PartialH, DoneH)  #51 (line in Coconut source)
    _coconut_union_HeaderParser.__union__ = _coconut_union_HeaderParser  #51 (line in Coconut source)
    HeaderParser = _coconut_union_HeaderParser  #51 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Parser: 'Parser[_coconut.typing.Any]'  #68 (line in Coconut source)
class _coconut_union_Parser(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #68 (line in Coconut source)
    """
    data Parser a = Fail ByteString String
                  | Many [Either String a] (ByteString -> Parser a)
                  | Done [Either String a]
    -- reads records: malformed data (with what wasn't read), some records and
    --  a function to give the next piece of the input to, or the last records
    """  #75 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parser[_coconut.typing.Any]], ...]]'  #68 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parser[_coconut.typing.Any]]]'  #68 (line in Coconut source)
    else:  #68 (line in Coconut source)
        _coconut_union_variants = ('Fail', 'Many', 'Done')  #68 (line in Coconut source)

    if TYPE_CHECKING:  #80 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Fail[_coconut_typevar_A_1], Many[_coconut_typevar_A_1], Done[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Parser[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #80 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[Fail[_coconut_typevar_A_1], Many[_coconut_typevar_A_1], Done[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            if _coconut.isinstance(self, Fail) or _coconut.isinstance(self, Many) or _coconut.isinstance(self, Done):  #80 (line in Coconut source)
                pass  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(self)  #80 (line in Coconut source)

    else:  #80 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #80 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #80 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
            if not _coconut_match_check_1:  #82 (line in Coconut source)
                if TYPE_CHECKING:  #82 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #82 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_sentinel  #82 (line in Coconut source)
                    rest = _coconut_sentinel  #82 (line in Coconut source)
                    msg = _coconut_sentinel  #82 (line in Coconut source)
                if _coconut_match_args_len == 2:  #82 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #82 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Fail):  #82 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Fail and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Fail, 'Fail', 2)  #82 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_9[0]  #82 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_9[1]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_1 = True  #82 (line in Coconut source)
                if _coconut_match_check_1:  #82 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #82 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #82 (line in Coconut source)

                    return Fail(rest, msg)  #82 (line in Coconut source)

            if not _coconut_match_check_1:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
                if TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                    _coconut_match_set_name_recs = _coconut_sentinel  #83 (line in Coconut source)
                    _coconut_match_set_name_feed = _coconut_sentinel  #83 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #83 (line in Coconut source)
                    recs = _coconut_sentinel  #83 (line in Coconut source)
                    feed = _coconut_sentinel  #83 (line in Coconut source)
                    func = _coconut_sentinel  #83 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #83 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Many):  #83 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Many and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Many, 'Many', 2)  #83 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #83 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_recs = _coconut_match_temp_12[0]  #83 (line in Coconut source)
                            _coconut_match_set_name_feed = _coconut_match_temp_12[1]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    recs = _coconut_match_set_name_recs  #83 (line in Coconut source)
                    feed = _coconut_match_set_name_feed  #83 (line in Coconut source)
                    func = _coconut_match_set_name_func  #83 (line in Coconut source)

                    return Many([(fmap)(func, rec) for rec in recs], _coconut_base_compose(feed, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #83 (line in Coconut source)

            if not _coconut_match_check_1:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                    _coconut_match_set_name_recs = _coconut_sentinel  #84 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #84 (line in Coconut source)
                    recs = _coconut_sentinel  #84 (line in Coconut source)
                    func = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Done):  #84 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Done and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Done, 'Done', 1)  #84 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #84 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_recs = _coconut_match_temp_15[0]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    recs = _coconut_match_set_name_recs  #84 (line in Coconut source)
                    func = _coconut_match_set_name_func  #84 (line in Coconut source)

                    return Done([(fmap)(func, rec) for rec in recs])  #84 (line in Coconut source)



            if _coconut_match_check_1 is False:  #80 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #80 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #68 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parser'))(_coconut_union_Parser)  #68 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_Fail(_coconut.typing.Tuple['bytes', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #76 (line in Coconut source)
        __match_args__ = ('rest', 'msg')  #76 (line in Coconut source)
        def __new__(cls, rest: 'bytes', msg: 'str') -> 'Fail[_coconut.typing.Any]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def rest(self) -> 'bytes':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def msg(self) -> 'str':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_Fail(_coconut.typing.NamedTuple("Fail", [("rest", 'bytes'), ("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class Fail(_coconut_union_Parser[_coconut_typevar_A_1], _coconut_data_fields_Fail[_coconut_typevar_A_1], _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('rest', 'msg')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        rest: bytes  #76 (line in Coconut source)
        msg: str  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, msg,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'msg'))  #76 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.typing.Tuple['T.List[Either[str, _coconut_typevar_A_1]]', '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
        __match_args__ = ('records', 'feed')  #77 (line in Coconut source)
        def __new__(cls, records: 'T.List[Either[str, _coconut_typevar_A_1]]', feed: '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]'):  #77 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def records(self) -> 'T.List[Either[str, _coconut_typevar_A_1]]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def feed(self) -> '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.typing.NamedTuple("Many", [("records", 'T.List[Either[str, _coconut_typevar_A_1]]'), ("feed", '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
class Many(_coconut_union_Parser[_coconut_typevar_A_1], _coconut_data_fields_Many[_coconut_typevar_A_1], _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('records', 'feed')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        records: T.List[Either[str, _coconut_typevar_A_1]]  #77 (line in Coconut source)
        feed: _coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (records, feed,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('records', 'feed'))  #77 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.typing.Tuple['T.List[Either[str, _coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __match_args__ = ('records',)  #78 (line in Coconut source)
        def __new__(cls, records: 'T.List[Either[str, _coconut_typevar_A_1]]'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def records(self) -> 'T.List[Either[str, _coconut_typevar_A_1]]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.typing.NamedTuple("Done", [("records", 'T.List[Either[str, _coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Done(_coconut_union_Parser[_coconut_typevar_A_1], _coconut_data_fields_Done[_coconut_typevar_A_1], _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('records',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        records: T.List[Either[str, _coconut_typevar_A_1]]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (records,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('records',))  #78 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    Parser = _coconut.typing.Union[Fail[_coconut_typevar_A_1], Many[_coconut_typevar_A_1], Done[_coconut_typevar_A_1]]  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    _coconut_union_Parser.__union_variants__ = (Fail, Many, Done)  #68 (line in Coconut source)
    _coconut_union_Parser.__union__ = _coconut_union_Parser  #68 (line in Coconut source)
    Parser = _coconut_union_Parser  #68 (line in Coconut source)

def _record_pattern(opts: DecodeOptions) -> str:  #87 (line in Coconut source)
    """
    A regular expression for a record with its line ending. (A carriage return
    at the end of what there is so far might be the first half of one.)
    """  #91 (line in Coconut source)
    _coconut_where_delim_0 = _re.escape(opts.decDelimiter)  #93 (line in Coconut source)
    _coconut_where_unquoted_0 = f"(?:(?!{_coconut_where_delim_0})[^\r\n])*"  #94 (line in Coconut source)
    _coconut_where_field_0 = f'(?:"[^"]*(?:""[^"]*)*"(?!"){_coconut_where_unquoted_0}|(?!"){_coconut_where_unquoted_0})'  #95 (line in Coconut source)


    return f"{_coconut_where_field_0}(?:{_coconut_where_delim_0}{_coconut_where_field_0})*(?:\r\n|\n|\r(?!\n|\\Z))"  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_pattern)  #87 (line in Coconut source)


def _matcher(pattern: str) -> _coconut.typing.Callable[[bytes], int]:  #98 (line in Coconut source)
    """How much of the start of some data matches a pattern (zero if it doesn't)."""  #99 (line in Coconut source)
    return _coconut_base_compose(_re.compile(pattern.encode()).match, ((lambda found: found.end() if found else 0), 0, False))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matcher)  #98 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _bytes(piece: _coconut.typing.Union[str, bytes]) -> bytes:  #103 (line in Coconut source)
    if (isinstance)(piece, str):  #104 (line in Coconut source)
        return _coconut_tail_call_of(piece.encode)(errors="surrogateescape")  #104 (line in Coconut source)
    return bytes(piece)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #103 (line in Coconut source)


def _read(opts: DecodeOptions, bs: bytes) -> T.List[Either[str, T.List[str]]]:  #107 (line in Coconut source)
    return list(_records(opts, _io.StringIO(_text(bs), newline="")))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #107 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def decodeHeader() -> HeaderParser[bytes]:  #111 (line in Coconut source)
    """
    decodeHeader :: HeaderParser ByteString
    -- reads just a header, and gives the part of the input after it
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(decodeHeaderWith)(defaultDecodeOptions)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHeader)  #111 (line in Coconut source)


def decodeHeaderWith(opts: DecodeOptions) -> HeaderParser[bytes]:  #119 (line in Coconut source)
    """
    decodeHeaderWith :: DecodeOptions -> HeaderParser ByteString
    """  #122 (line in Coconut source)
    return PartialH(_coconut_partial(_feed_header, opts, _matcher(f"[\r\n]*(?![\r\n]|\\Z){_record_pattern(opts)}"), b""))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHeaderWith)  #119 (line in Coconut source)


def _feed_header(opts: DecodeOptions, size: _coconut.typing.Callable[[bytes], int], before: bytes, piece: _coconut.typing.Union[str, bytes]) -> HeaderParser[bytes]:  #126 (line in Coconut source)
    bs = before + _bytes(piece)  #127 (line in Coconut source)
    end = size(bs) if piece else len(bs)  #128 (line in Coconut source)
    if piece and not end:  #129 (line in Coconut source)
        return PartialH(_coconut_partial(_feed_header, opts, size, bs))  #130 (line in Coconut source)
    _coconut_case_match_to_0 = _read(opts, bs[:end])  #131 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #132 (line in Coconut source)
    if TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #132 (line in Coconut source)
        _coconut_match_set_name_names = _coconut_sentinel  #132 (line in Coconut source)
        names = _coconut_sentinel  #132 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #132 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_case_match_to_0[0]  #132 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_16, Right):  #132 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut.matched_fields  #132 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #132 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_17[0]  #132 (line in Coconut source)
                _coconut_case_match_check_0 = True  #132 (line in Coconut source)
    if _coconut_case_match_check_0:  #132 (line in Coconut source)
        names = _coconut_match_set_name_names  #132 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #132 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Right(names)]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
        return DoneH(names, bs[end:])  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #134 (line in Coconut source)
            msg = _coconut_sentinel  #134 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #134 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_case_match_to_0[0]  #134 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_18, Left):  #134 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut.matched_fields  #134 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #134 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_19[0]  #134 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
        if _coconut_case_match_check_0:  #134 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #134 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #134 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Left(msg)]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
            return FailH(bs, msg)  #135 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        return FailH(bs, "parse error: there is no header")  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed_header)  #126 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def decode(tp: T.Any, hasHeader: HeaderOption) -> Parser[T.Any]:  #140 (line in Coconut source)
    """
    decode :: FromRecord a => HasHeader -> Parser a
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(decodeWith)(defaultDecodeOptions, tp, hasHeader)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def decodeWith(opts: DecodeOptions, tp: T.Any, hasHeader: HeaderOption) -> Parser[T.Any]:  #147 (line in Coconut source)
    """
    decodeWith :: FromRecord a => DecodeOptions -> HasHeader -> Parser a
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(decodeWithP)(_coconut_partial(parseRecord, tp), opts, hasHeader)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWith)  #147 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def decodeWithP(convert: _coconut.typing.Callable[[T.List[str]], Either[str, _coconut_typevar_A_2]], opts: DecodeOptions, hasHeader: HeaderOption) -> Parser[_coconut_typevar_A_2]:  #154 (line in Coconut source)
        """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> Parser a
    """  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(convert: _coconut.typing.Callable[[T.List[str]], Either[str, _coconut_typevar_A_2]], opts: DecodeOptions, hasHeader: HeaderOption) -> None:  #154 (line in Coconut source)
        if _coconut.isinstance(hasHeader, _coconut.unhandled_data_type(HasHeader, 0)[0] or HasHeader) or _coconut.isinstance(hasHeader, _coconut.unhandled_data_type(NoHeader, 0)[0] or NoHeader):  #154 (line in Coconut source)
            pass  #154 (line in Coconut source)
        else:  #154 (line in Coconut source)
            _coconut.match_must_be_total(hasHeader)  #154 (line in Coconut source)

else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('3 convert, opts, hasHeader', {"opts": 'DecodeOptions', "hasHeader": 'HeaderOption'})  #157 (line in Coconut source)
    def decodeWithP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> Parser a
    """  #154 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #154 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        if not _coconut_match_check_2:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_sentinel  #159 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #159 (line in Coconut source)
                convert = _coconut_sentinel  #159 (line in Coconut source)
                opts = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #159 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #159 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, HasHeader):  #159 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, HasHeader, 'HasHeader', 0)  # type: _coconut.matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #159 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #159 (line in Coconut source)

                return _coconut_tail_call_of(_after_header)(_coconut_partial(_start, convert, opts), decodeHeaderWith(opts))  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #160 (line in Coconut source)
                convert = _coconut_sentinel  #160 (line in Coconut source)
                opts = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #160 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, NoHeader):  #160 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, NoHeader, 'NoHeader', 0)  # type: _coconut.matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #160 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #160 (line in Coconut source)

                return Many([], _start(convert, opts))  #160 (line in Coconut source)



        if _coconut_match_check_2 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def decodeWithP[A]:', _coconut_match_args)  #154 (line in Coconut source)




if TYPE_CHECKING:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def _after_header(start: _coconut.typing.Callable[[], (_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[T.Any]])], parser: HeaderParser[bytes]) -> Parser[T.Any]:  #163 (line in Coconut source)
        """A Parser that reads a header first."""  #163 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #163 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(start: _coconut.typing.Callable[[], (_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[T.Any]])], parser: HeaderParser[bytes]) -> None:  #163 (line in Coconut source)
        if _coconut.isinstance(parser, FailH) or _coconut.isinstance(parser, PartialH) or _coconut.isinstance(parser, DoneH):  #163 (line in Coconut source)
            pass  #163 (line in Coconut source)
        else:  #163 (line in Coconut source)
            _coconut.match_must_be_total(parser)  #163 (line in Coconut source)

else:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    @_coconut_match_params('2 start, parser', {"start": '_coconut.typing.Callable[[], (_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[T.Any]])]', "parser": 'HeaderParser[bytes]', "return": 'Parser[T.Any]'})  #164 (line in Coconut source)
    def _after_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)
        """A Parser that reads a header first."""  #163 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #163 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #166 (line in Coconut source)
                rest = _coconut_sentinel  #166 (line in Coconut source)
                msg = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 2:  #166 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, FailH):  #166 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is FailH and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, FailH, 'FailH', 2)  #166 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_25[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_25[1]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
            if _coconut_match_check_3:  #166 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #166 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #166 (line in Coconut source)

                return Fail(rest, msg)  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_sentinel  #167 (line in Coconut source)
                start = _coconut_sentinel  #167 (line in Coconut source)
                feed = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("start" not in _coconut_match_kwargs):  #167 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, PartialH):  #167 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is PartialH and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, PartialH, 'PartialH', 1)  #167 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_feed = _coconut_match_temp_27[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_3 = True  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)
                start = _coconut_match_set_name_start  #167 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #167 (line in Coconut source)

                return Many([], _coconut_base_compose(feed, (_coconut_partial(_after_header, start), 0, False)))  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #168 (line in Coconut source)
                start = _coconut_sentinel  #168 (line in Coconut source)
                rest = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("start" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, DoneH):  #168 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is DoneH and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, DoneH, 'DoneH', 2)  #168 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_29[1]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                start = _coconut_match_set_name_start  #168 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #168 (line in Coconut source)

                if rest:  #168 (line in Coconut source)
                    return _coconut_tail_call_of(start())(rest)  #168 (line in Coconut source)
                return Many([], start())  #168 (line in Coconut source)



        if _coconut_match_check_3 is False:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_header:', _coconut_match_args)  #163 (line in Coconut source)




def _start(convert: _coconut.typing.Callable[[T.Any], Either], opts: DecodeOptions) -> (_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[T.Any]]):  #171 (line in Coconut source)
    return _coconut_partial(_feed, convert, opts, _matcher(f"(?:{_record_pattern(opts)})*"), b"")  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #171 (line in Coconut source)


def _feed(  #175 (line in Coconut source)
    convert: _coconut.typing.Callable[[T.Any], Either], opts: DecodeOptions, size: _coconut.typing.Callable[[bytes], int], before: bytes, piece: _coconut.typing.Union[str, bytes]  #176 (line in Coconut source)
    ) -> Parser[T.Any]:  #177 (line in Coconut source)
    bs = before + _bytes(piece)  #178 (line in Coconut source)
    end = size(bs) if piece else len(bs)  #179 (line in Coconut source)
    recs = _read(opts, bs[:end])  #180 (line in Coconut source)
    good = [convert(rec.x) for rec in recs if (isinstance)(rec, Right)]  #181 (line in Coconut source)
    malformed = [rec.x for rec in recs if (isinstance)(rec, Left)]  #182 (line in Coconut source)
    if malformed:  #183 (line in Coconut source)
        return Many(good, lambda more: Fail(bs + _bytes(more), malformed[0])) if good else Fail(bs, malformed[0])  #184 (line in Coconut source)
    return Many(good, _coconut_partial(_feed, convert, opts, size, bs[end:])) if piece else Done(good)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #175 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def decodeByName(tp: T.Any) -> HeaderParser[Parser[T.Any]]:  #188 (line in Coconut source)
    """
    decodeByName :: FromNamedRecord a => HeaderParser (Parser a)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWith)(defaultDecodeOptions, tp)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByName)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def decodeByNameWith(opts: DecodeOptions, tp: T.Any) -> HeaderParser[Parser[T.Any]]:  #195 (line in Coconut source)
    """
    decodeByNameWith :: FromNamedRecord a => DecodeOptions -> HeaderParser (Parser a)
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWithP)(_coconut_partial(parseNamedRecord, tp), opts)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWith)  #195 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def decodeByNameWithP(convert: _coconut.typing.Callable[[NamedRecord], Either[str, _coconut_typevar_A_3]], opts: DecodeOptions) -> HeaderParser[Parser[_coconut_typevar_A_3]]:  #202 (line in Coconut source)
    """
    decodeByNameWithP :: (NamedRecord -> Parser a) -> DecodeOptions -> HeaderParser (Parser a)
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_then_records)(convert, opts, decodeHeaderWith(opts))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWithP)  #202 (line in Coconut source)


if TYPE_CHECKING:  #209 (line in Coconut source)
    def _then_records(convert: T.Any, opts: DecodeOptions, parser: HeaderParser[bytes]) -> HeaderParser[Parser[T.Any]]:  #209 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #209 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(convert: T.Any, opts: DecodeOptions, parser: HeaderParser[bytes]) -> None:  #209 (line in Coconut source)
        if _coconut.isinstance(parser, FailH) or _coconut.isinstance(parser, PartialH) or _coconut.isinstance(parser, DoneH):  #209 (line in Coconut source)
            pass  #209 (line in Coconut source)
        else:  #209 (line in Coconut source)
            _coconut.match_must_be_total(parser)  #209 (line in Coconut source)

else:  #209 (line in Coconut source)
    @_coconut_match_params('3 convert, opts, parser', {"convert": 'T.Any', "opts": 'DecodeOptions', "parser": 'HeaderParser[bytes]', "return": 'HeaderParser[Parser[T.Any]]'})  #209 (line in Coconut source)
    def _then_records(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #209 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_4:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #211 (line in Coconut source)
                rest = _coconut_sentinel  #211 (line in Coconut source)
                msg = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 3:  #211 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FailH):  #211 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is FailH and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, FailH, 'FailH', 2)  #211 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_31[0]  #211 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_31[1]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_4 = True  #211 (line in Coconut source)
            if _coconut_match_check_4:  #211 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #211 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #211 (line in Coconut source)

                return FailH(rest, msg)  #211 (line in Coconut source)

        if not _coconut_match_check_4:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_sentinel  #212 (line in Coconut source)
                convert = _coconut_sentinel  #212 (line in Coconut source)
                opts = _coconut_sentinel  #212 (line in Coconut source)
                feed = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #212 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, PartialH):  #212 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is PartialH and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, PartialH, 'PartialH', 1)  #212 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_feed = _coconut_match_temp_33[0]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_4 = True  #212 (line in Coconut source)
            if _coconut_match_check_4:  #212 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #212 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #212 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #212 (line in Coconut source)

                return PartialH(_coconut_base_compose(feed, (_coconut_partial(_then_records, convert, opts), 0, False)))  #212 (line in Coconut source)

        if not _coconut_match_check_4:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #213 (line in Coconut source)
                convert = _coconut_sentinel  #213 (line in Coconut source)
                opts = _coconut_sentinel  #213 (line in Coconut source)
                names = _coconut_sentinel  #213 (line in Coconut source)
                rest = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #213 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, DoneH):  #213 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is DoneH and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, DoneH, 'DoneH', 2)  #213 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_35[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_35[1]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_4 = True  #213 (line in Coconut source)
            if _coconut_match_check_4:  #213 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #213 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #213 (line in Coconut source)
                names = _coconut_match_set_name_names  #213 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #213 (line in Coconut source)

                _coconut_where_start_0 = _start(lambda rec: convert(dict(zip(names, rec))), opts)  #214 (line in Coconut source)


# Encoding:


                return DoneH(names, _coconut_where_start_0(rest) if rest else Many([], _coconut_where_start_0))  #213 (line in Coconut source)


        if _coconut_match_check_4 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _then_records:', _coconut_match_args)  #209 (line in Coconut source)




class _Records(Rope):  #220 (line in Coconut source)
    """Some records to write, as a Monoid that's quick to put together."""  #221 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    _empty = ()  #223 (line in Coconut source)

    def rows(self) -> T.List[T.Any]:  #225 (line in Coconut source)
        return ((list)(  #228 (line in Coconut source)
            (flatten)(  #227 (line in Coconut source)
            self.chunks())))  #226 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #231 (line in Coconut source)
        return type(self) is type(other) and self.rows() == other.rows()  #231 (line in Coconut source)


    def __hash__(self) -> int:  #233 (line in Coconut source)
        return hash(tuple(self.rows()))  #233 (line in Coconut source)


    def __repr__(self) -> str:  #235 (line in Coconut source)
        return f"<{type(self).__name__} {self.rows()!r}>"  #235 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #235 (line in Coconut source)

class Builder(_Records):  #238 (line in Coconut source)
    """
    newtype Builder a
    -- records to encode, which is a Monoid
    """  #242 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)


class NamedBuilder(_Records):  #246 (line in Coconut source)
    """
    newtype NamedBuilder a
    -- named records to encode, which is a Monoid
    """  #250 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)


def encodeRecord(x: T.Any) -> Builder:  #254 (line in Coconut source)
    """
    encodeRecord :: ToRecord a => a -> Builder a
    """  #257 (line in Coconut source)
    return Builder((x,))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRecord)  #254 (line in Coconut source)


def encodeNamedRecord(x: T.Any) -> NamedBuilder:  #261 (line in Coconut source)
    """
    encodeNamedRecord :: ToNamedRecord a => a -> NamedBuilder a
    """  #264 (line in Coconut source)
    return NamedBuilder((x,))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeNamedRecord)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def encode(builder: Builder) -> bytes:  #268 (line in Coconut source)
    """
    encode :: ToRecord a => Builder a -> ByteString
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(encodeWith)(defaultEncodeOptions, builder)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def encodeWith(opts: EncodeOptions, builder: Builder) -> bytes:  #275 (line in Coconut source)
    """
    encodeWith :: ToRecord a => EncodeOptions -> Builder a -> ByteString
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeWith)(opts, builder.rows())  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def encodeByName(names: Header, builder: NamedBuilder) -> bytes:  #282 (line in Coconut source)
    """
    encodeByName :: ToNamedRecord a => Header -> NamedBuilder a -> ByteString
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(encodeByNameWith)(defaultEncodeOptions, names, builder)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByName)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def encodeByNameWith(opts: EncodeOptions, names: Header, builder: NamedBuilder) -> bytes:  #289 (line in Coconut source)
    """
    encodeByNameWith :: ToNamedRecord a => EncodeOptions -> Header -> NamedBuilder a -> ByteString
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeByNameWith)(opts, names, builder.rows())  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByNameWith)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def encodeDefaultOrderedByName(builder: NamedBuilder, tp: T.Any=None) -> bytes:  #296 (line in Coconut source)
    """
    encodeDefaultOrderedByName :: (DefaultOrdered a, ToNamedRecord a) => NamedBuilder a -> ByteString
    -- (without any records, there's only a header if tp says what their type is)
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(encodeDefaultOrderedByNameWith)(defaultEncodeOptions, builder, tp)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByName)  #296 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def encodeDefaultOrderedByNameWith(opts: EncodeOptions, builder: NamedBuilder, tp: T.Any=None) -> bytes:  #304 (line in Coconut source)
    """
    encodeDefaultOrderedByNameWith :: (DefaultOrdered a, ToNamedRecord a) => EncodeOptions -> NamedBuilder a -> ByteString
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeDefaultOrderedByNameWith)(opts, builder.rows(), tp)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByNameWith)  #304 (line in Coconut source)


__all__ = [  #311 (line in Coconut source)
    "HeaderParser",  #312 (line in Coconut source)
    "FailH",  #313 (line in Coconut source)
    "PartialH",  #314 (line in Coconut source)
    "DoneH",  #315 (line in Coconut source)
    "decodeHeader",  #316 (line in Coconut source)
    "decodeHeaderWith",  #317 (line in Coconut source)
    "Parser",  #318 (line in Coconut source)
    "Fail",  #319 (line in Coconut source)
    "Many",  #320 (line in Coconut source)
    "Done",  #321 (line in Coconut source)
    "HasHeader",  #322 (line in Coconut source)
    "NoHeader",  #323 (line in Coconut source)
    "decode",  #324 (line in Coconut source)
    "decodeWith",  #325 (line in Coconut source)
    "decodeWithP",  #326 (line in Coconut source)
    "decodeByName",  #327 (line in Coconut source)
    "decodeByNameWith",  #328 (line in Coconut source)
    "decodeByNameWithP",  #329 (line in Coconut source)
    "Builder",  #330 (line in Coconut source)
    "NamedBuilder",  #331 (line in Coconut source)
    "encode",  #332 (line in Coconut source)
    "encodeWith",  #333 (line in Coconut source)
    "encodeRecord",  #334 (line in Coconut source)
    "encodeByName",  #335 (line in Coconut source)
    "encodeByNameWith",  #336 (line in Coconut source)
    "encodeDefaultOrderedByName",  #337 (line in Coconut source)
    "encodeDefaultOrderedByNameWith",  #338 (line in Coconut source)
    "encodeNamedRecord"]  #339 (line in Coconut source)
