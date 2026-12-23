#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x509d614c

# Compiled with Coconut version 3.4.0-post_dev34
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
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
from prelude.typevars import TypeForm  #45 (line in Coconut source)
import prelude.Data.Csv as _Csv  #46 (line in Coconut source)


# Decoding:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_HeaderParser: 'HeaderParser[_coconut.typing.Any]'  #52 (line in Coconut source)
class _coconut_union_HeaderParser(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
    """
    data HeaderParser a = FailH ByteString String | PartialH (ByteString -> HeaderParser a) | DoneH Header a
    -- reads a header: malformed data (with what wasn't read), a function to
    --  give the next piece of the input to, or the header and what's next
    """  #57 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_HeaderParser[_coconut.typing.Any]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HeaderParser[_coconut.typing.Any]]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('FailH', 'PartialH', 'DoneH')  #52 (line in Coconut source)

    if TYPE_CHECKING:  #62 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[FailH[_coconut_typevar_A_0], PartialH[_coconut_typevar_A_0], DoneH[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> HeaderParser[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #62 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[FailH[_coconut_typevar_A_0], PartialH[_coconut_typevar_A_0], DoneH[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
            if _coconut.isinstance(self, FailH) or _coconut.isinstance(self, PartialH) or _coconut.isinstance(self, DoneH):  #62 (line in Coconut source)
                pass  #62 (line in Coconut source)
            else:  #62 (line in Coconut source)
                _coconut.match_must_be_total(self)  #62 (line in Coconut source)

    else:  #62 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #62 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #62 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #62 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
            if not _coconut_match_check_0:  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #64 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_sentinel  #64 (line in Coconut source)
                    rest = _coconut_sentinel  #64 (line in Coconut source)
                    msg = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 2:  #64 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, FailH):  #64 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FailH and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, FailH, 'FailH', 2)  #64 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_1[0]  #64 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_1[1]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #64 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #64 (line in Coconut source)

                    return FailH(rest, msg)  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                    _coconut_match_set_name_feed = _coconut_sentinel  #65 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #65 (line in Coconut source)
                    feed = _coconut_sentinel  #65 (line in Coconut source)
                    func = _coconut_sentinel  #65 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #65 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, PartialH):  #65 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PartialH and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, PartialH, 'PartialH', 1)  #65 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #65 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_feed = _coconut_match_temp_4[0]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    feed = _coconut_match_set_name_feed  #65 (line in Coconut source)
                    func = _coconut_match_set_name_func  #65 (line in Coconut source)

                    return PartialH(_coconut_base_compose(feed, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #65 (line in Coconut source)

            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_sentinel  #66 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #66 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #66 (line in Coconut source)
                    names = _coconut_sentinel  #66 (line in Coconut source)
                    x = _coconut_sentinel  #66 (line in Coconut source)
                    func = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #66 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, DoneH):  #66 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is DoneH and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, DoneH, 'DoneH', 2)  #66 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #66 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #66 (line in Coconut source)
                            _coconut_match_set_name_names = _coconut_match_temp_7[0]  #66 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[1]  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    names = _coconut_match_set_name_names  #66 (line in Coconut source)
                    x = _coconut_match_set_name_x  #66 (line in Coconut source)
                    func = _coconut_match_set_name_func  #66 (line in Coconut source)

                    return DoneH(names, func(x))  #66 (line in Coconut source)



            if _coconut_match_check_0 is False:  #62 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #52 (line in Coconut source)
_coconut.class_named(_coconut_py_str('HeaderParser'))(_coconut_union_HeaderParser)  #52 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_FailH(_coconut.typing.Tuple['bytes', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __match_args__ = ('rest', 'msg')  #58 (line in Coconut source)
        def __new__(cls, rest: 'bytes', msg: 'str') -> 'FailH[_coconut.typing.Any]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def rest(self) -> 'bytes':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def msg(self) -> 'str':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_FailH(_coconut.typing.NamedTuple("FailH", [("rest", 'bytes'), ("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class FailH(_coconut_union_HeaderParser[_coconut_typevar_A_0], _coconut_data_fields_FailH[_coconut_typevar_A_0], _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('rest', 'msg')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        rest: bytes  #58 (line in Coconut source)
        msg: str  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, msg,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'msg'))  #58 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_PartialH(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('feed',)  #59 (line in Coconut source)
        def __new__(cls, feed: '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def feed(self) -> '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_PartialH(_coconut.typing.NamedTuple("PartialH", [("feed", '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class PartialH(_coconut_union_HeaderParser[_coconut_typevar_A_0], _coconut_data_fields_PartialH[_coconut_typevar_A_0], _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('feed',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        feed: _coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (feed,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('feed',))  #59 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields_DoneH(_coconut.typing.Tuple['Header', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __match_args__ = ('header', 'value')  #60 (line in Coconut source)
        def __new__(cls, header: 'Header', value: '_coconut_typevar_A_0'):  #60 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def header(self) -> 'Header':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields_DoneH(_coconut.typing.NamedTuple("DoneH", [("header", 'Header'), ("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class DoneH(_coconut_union_HeaderParser[_coconut_typevar_A_0], _coconut_data_fields_DoneH[_coconut_typevar_A_0], _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('header', 'value')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        header: Header  #60 (line in Coconut source)
        value: _coconut_typevar_A_0  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (header, value,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('header', 'value'))  #60 (line in Coconut source)
if TYPE_CHECKING:  #52 (line in Coconut source)
    HeaderParser = _coconut.typing.Union[FailH[_coconut_typevar_A_0], PartialH[_coconut_typevar_A_0], DoneH[_coconut_typevar_A_0]]  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_HeaderParser.__union_variants__ = (FailH, PartialH, DoneH)  #52 (line in Coconut source)
    _coconut_union_HeaderParser.__union__ = _coconut_union_HeaderParser  #52 (line in Coconut source)
    HeaderParser = _coconut_union_HeaderParser  #52 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Parser: 'Parser[_coconut.typing.Any]'  #69 (line in Coconut source)
class _coconut_union_Parser(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #69 (line in Coconut source)
    """
    data Parser a = Fail ByteString String
                  | Many [Either String a] (ByteString -> Parser a)
                  | Done [Either String a]
    -- reads records: malformed data (with what wasn't read), some records and
    --  a function to give the next piece of the input to, or the last records
    """  #76 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parser[_coconut.typing.Any]], ...]]'  #69 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parser[_coconut.typing.Any]]]'  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        _coconut_union_variants = ('Fail', 'Many', 'Done')  #69 (line in Coconut source)

    if TYPE_CHECKING:  #81 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Fail[_coconut_typevar_A_1], Many[_coconut_typevar_A_1], Done[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Parser[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #81 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[Fail[_coconut_typevar_A_1], Many[_coconut_typevar_A_1], Done[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            if _coconut.isinstance(self, Fail) or _coconut.isinstance(self, Many) or _coconut.isinstance(self, Done):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(self)  #81 (line in Coconut source)

    else:  #81 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #81 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #81 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #81 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
            if not _coconut_match_check_1:  #83 (line in Coconut source)
                if TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #83 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_sentinel  #83 (line in Coconut source)
                    rest = _coconut_sentinel  #83 (line in Coconut source)
                    msg = _coconut_sentinel  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Fail):  #83 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Fail and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Fail, 'Fail', 2)  #83 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_9[0]  #83 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_9[1]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #83 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #83 (line in Coconut source)

                    return Fail(rest, msg)  #83 (line in Coconut source)

            if not _coconut_match_check_1:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                    _coconut_match_set_name_recs = _coconut_sentinel  #84 (line in Coconut source)
                    _coconut_match_set_name_feed = _coconut_sentinel  #84 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #84 (line in Coconut source)
                    recs = _coconut_sentinel  #84 (line in Coconut source)
                    feed = _coconut_sentinel  #84 (line in Coconut source)
                    func = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Many):  #84 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Many and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Many, 'Many', 2)  #84 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #84 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_recs = _coconut_match_temp_12[0]  #84 (line in Coconut source)
                            _coconut_match_set_name_feed = _coconut_match_temp_12[1]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    recs = _coconut_match_set_name_recs  #84 (line in Coconut source)
                    feed = _coconut_match_set_name_feed  #84 (line in Coconut source)
                    func = _coconut_match_set_name_func  #84 (line in Coconut source)

                    return Many([(fmap)(func, rec) for rec in recs], _coconut_base_compose(feed, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #84 (line in Coconut source)

            if not _coconut_match_check_1:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                if TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                    _coconut_match_set_name_recs = _coconut_sentinel  #85 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #85 (line in Coconut source)
                    recs = _coconut_sentinel  #85 (line in Coconut source)
                    func = _coconut_sentinel  #85 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #85 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Done):  #85 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Done and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Done, 'Done', 1)  #85 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #85 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #85 (line in Coconut source)
                            _coconut_match_set_name_recs = _coconut_match_temp_15[0]  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_1 = True  #85 (line in Coconut source)
                if _coconut_match_check_1:  #85 (line in Coconut source)
                    recs = _coconut_match_set_name_recs  #85 (line in Coconut source)
                    func = _coconut_match_set_name_func  #85 (line in Coconut source)

                    return Done([(fmap)(func, rec) for rec in recs])  #85 (line in Coconut source)



            if _coconut_match_check_1 is False:  #81 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parser'))(_coconut_union_Parser)  #69 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields_Fail(_coconut.typing.Tuple['bytes', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
        __match_args__ = ('rest', 'msg')  #77 (line in Coconut source)
        def __new__(cls, rest: 'bytes', msg: 'str') -> 'Fail[_coconut.typing.Any]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def rest(self) -> 'bytes':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def msg(self) -> 'str':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields_Fail(_coconut.typing.NamedTuple("Fail", [("rest", 'bytes'), ("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
class Fail(_coconut_union_Parser[_coconut_typevar_A_1], _coconut_data_fields_Fail[_coconut_typevar_A_1], _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('rest', 'msg')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        rest: bytes  #77 (line in Coconut source)
        msg: str  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, msg,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'msg'))  #77 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.typing.Tuple['T.List[Either[str, _coconut_typevar_A_1]]', '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __match_args__ = ('records', 'feed')  #78 (line in Coconut source)
        def __new__(cls, records: 'T.List[Either[str, _coconut_typevar_A_1]]', feed: '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def records(self) -> 'T.List[Either[str, _coconut_typevar_A_1]]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def feed(self) -> '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.typing.NamedTuple("Many", [("records", 'T.List[Either[str, _coconut_typevar_A_1]]'), ("feed", '_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Many(_coconut_union_Parser[_coconut_typevar_A_1], _coconut_data_fields_Many[_coconut_typevar_A_1], _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('records', 'feed')  #78 (line in Coconut source)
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
        feed: _coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[_coconut_typevar_A_1]]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (records, feed,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('records', 'feed'))  #78 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.typing.Tuple['T.List[Either[str, _coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
        __match_args__ = ('records',)  #79 (line in Coconut source)
        def __new__(cls, records: 'T.List[Either[str, _coconut_typevar_A_1]]'):  #79 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def records(self) -> 'T.List[Either[str, _coconut_typevar_A_1]]':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.typing.NamedTuple("Done", [("records", 'T.List[Either[str, _coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
        __slots__ = ()  #79 (line in Coconut source)
class Done(_coconut_union_Parser[_coconut_typevar_A_1], _coconut_data_fields_Done[_coconut_typevar_A_1], _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('records',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        records: T.List[Either[str, _coconut_typevar_A_1]]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (records,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('records',))  #79 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    Parser = _coconut.typing.Union[Fail[_coconut_typevar_A_1], Many[_coconut_typevar_A_1], Done[_coconut_typevar_A_1]]  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _coconut_union_Parser.__union_variants__ = (Fail, Many, Done)  #69 (line in Coconut source)
    _coconut_union_Parser.__union__ = _coconut_union_Parser  #69 (line in Coconut source)
    Parser = _coconut_union_Parser  #69 (line in Coconut source)

def _record_pattern(opts: DecodeOptions) -> str:  #88 (line in Coconut source)
    """
    A regular expression for a record with its line ending. (A carriage return
    at the end of what there is so far might be the first half of one.)
    """  #92 (line in Coconut source)
    _coconut_where_delim_0 = _re.escape(opts.decDelimiter)  #94 (line in Coconut source)
    _coconut_where_unquoted_0 = f"(?:(?!{_coconut_where_delim_0})[^\r\n])*"  #95 (line in Coconut source)
    _coconut_where_field_0 = f'(?:"[^"]*(?:""[^"]*)*"(?!"){_coconut_where_unquoted_0}|(?!"){_coconut_where_unquoted_0})'  #96 (line in Coconut source)


    return f"{_coconut_where_field_0}(?:{_coconut_where_delim_0}{_coconut_where_field_0})*(?:\r\n|\n|\r(?!\n|\\Z))"  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_pattern)  #88 (line in Coconut source)


def _matcher(pattern: str) -> _coconut.typing.Callable[[bytes], int]:  #99 (line in Coconut source)
    """How much of the start of some data matches a pattern (zero if it doesn't)."""  #100 (line in Coconut source)
    return _coconut_base_compose(_re.compile(pattern.encode()).match, ((lambda found: found.end() if found else 0), 0, False))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matcher)  #99 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _bytes(piece: _coconut.typing.Union[str, bytes]) -> bytes:  #104 (line in Coconut source)
    if (isinstance)(piece, str):  #105 (line in Coconut source)
        return _coconut_tail_call_of(piece.encode)(errors="surrogateescape")  #105 (line in Coconut source)
    return bytes(piece)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #104 (line in Coconut source)


def _read(opts: DecodeOptions, bs: bytes) -> T.List[Either[str, T.List[str]]]:  #108 (line in Coconut source)
    return list(_records(opts, _io.StringIO(_text(bs), newline="")))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #108 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def decodeHeader() -> HeaderParser[bytes]:  #112 (line in Coconut source)
    """
    decodeHeader :: HeaderParser ByteString
    -- reads just a header, and gives the part of the input after it
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(decodeHeaderWith)(defaultDecodeOptions)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHeader)  #112 (line in Coconut source)


def decodeHeaderWith(opts: DecodeOptions) -> HeaderParser[bytes]:  #120 (line in Coconut source)
    """
    decodeHeaderWith :: DecodeOptions -> HeaderParser ByteString
    """  #123 (line in Coconut source)
    return PartialH(_coconut_partial(_feed_header, opts, _matcher(f"[\r\n]*(?![\r\n]|\\Z){_record_pattern(opts)}"), b""))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHeaderWith)  #120 (line in Coconut source)


def _feed_header(opts: DecodeOptions, size: _coconut.typing.Callable[[bytes], int], before: bytes, piece: _coconut.typing.Union[str, bytes]) -> HeaderParser[bytes]:  #127 (line in Coconut source)
    bs = before + _bytes(piece)  #128 (line in Coconut source)
    end = size(bs) if piece else len(bs)  #129 (line in Coconut source)
    if piece and not end:  #130 (line in Coconut source)
        return PartialH(_coconut_partial(_feed_header, opts, size, bs))  #131 (line in Coconut source)
    _coconut_case_match_to_0 = _read(opts, bs[:end])  #132 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #133 (line in Coconut source)
        _coconut_match_set_name_names = _coconut_sentinel  #133 (line in Coconut source)
        names = _coconut_sentinel  #133 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #133 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_case_match_to_0[0]  #133 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_16, Right):  #133 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #133 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_17[0]  #133 (line in Coconut source)
                _coconut_case_match_check_0 = True  #133 (line in Coconut source)
    if _coconut_case_match_check_0:  #133 (line in Coconut source)
        names = _coconut_match_set_name_names  #133 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #133 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Right(names)]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
        return DoneH(names, bs[end:])  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #135 (line in Coconut source)
            msg = _coconut_sentinel  #135 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #135 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_case_match_to_0[0]  #135 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_18, Left):  #135 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #135 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_19[0]  #135 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #135 (line in Coconut source)
        if _coconut_case_match_check_0:  #135 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #135 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #135 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Left(msg)]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
            return FailH(bs, msg)  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #137 (line in Coconut source)
        return FailH(bs, "parse error: there is no header")  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed_header)  #127 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_2], hasHeader: HeaderOption) -> Parser[_coconut_typevar_A_2]:  #141 (line in Coconut source)
    """
    decode :: FromRecord a => HasHeader -> Parser a
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(decodeWith)(defaultDecodeOptions, tp, hasHeader)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #141 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def decodeWith(opts: DecodeOptions, tp: TypeForm[_coconut_typevar_A_3], hasHeader: HeaderOption) -> Parser[_coconut_typevar_A_3]:  #148 (line in Coconut source)
    """
    decodeWith :: FromRecord a => DecodeOptions -> HasHeader -> Parser a
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(decodeWithP)(_coconut_partial(parseRecord, tp), opts, hasHeader)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWith)  #148 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def decodeWithP(convert: _coconut.typing.Callable[[T.List[str]], Either[str, _coconut_typevar_A_4]], opts: DecodeOptions, hasHeader: HeaderOption) -> Parser[_coconut_typevar_A_4]:  #155 (line in Coconut source)
        """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> Parser a
    """  #155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(convert: _coconut.typing.Callable[[T.List[str]], Either[str, _coconut_typevar_A_4]], opts: DecodeOptions, hasHeader: HeaderOption) -> None:  #155 (line in Coconut source)
        if _coconut.isinstance(hasHeader, _coconut.unhandled_data_type(HasHeader, 0)[0] or HasHeader) or _coconut.isinstance(hasHeader, _coconut.unhandled_data_type(NoHeader, 0)[0] or NoHeader):  #155 (line in Coconut source)
            pass  #155 (line in Coconut source)
        else:  #155 (line in Coconut source)
            _coconut.match_must_be_total(hasHeader)  #155 (line in Coconut source)

else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('3 convert, opts, hasHeader', {"opts": 'DecodeOptions', "hasHeader": 'HeaderOption'})  #158 (line in Coconut source)
    def decodeWithP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> Parser a
    """  #155 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #155 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #160 (line in Coconut source)
                convert = _coconut_sentinel  #160 (line in Coconut source)
                opts = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #160 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, HasHeader):  #160 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, HasHeader, 'HasHeader', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #160 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #160 (line in Coconut source)

                return _coconut_tail_call_of(_after_header)(_coconut_partial(_start, convert, opts), decodeHeaderWith(opts))  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #161 (line in Coconut source)
                convert = _coconut_sentinel  #161 (line in Coconut source)
                opts = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #161 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, NoHeader):  #161 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, NoHeader, 'NoHeader', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #161 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #161 (line in Coconut source)

                return Many([], _start(convert, opts))  #161 (line in Coconut source)



        if _coconut_match_check_2 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def decodeWithP[A]:', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




if TYPE_CHECKING:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def _after_header(start: _coconut.typing.Callable[[], (_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[T.Any]])], parser: HeaderParser[bytes]) -> Parser[T.Any]:  #164 (line in Coconut source)
        """A Parser that reads a header first."""  #164 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #164 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(start: _coconut.typing.Callable[[], (_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[T.Any]])], parser: HeaderParser[bytes]) -> None:  #164 (line in Coconut source)
        if _coconut.isinstance(parser, FailH) or _coconut.isinstance(parser, PartialH) or _coconut.isinstance(parser, DoneH):  #164 (line in Coconut source)
            pass  #164 (line in Coconut source)
        else:  #164 (line in Coconut source)
            _coconut.match_must_be_total(parser)  #164 (line in Coconut source)

else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('2 start, parser', {"start": '_coconut.typing.Callable[[], (_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[T.Any]])]', "parser": 'HeaderParser[bytes]', "return": 'Parser[T.Any]'})  #165 (line in Coconut source)
    def _after_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """A Parser that reads a header first."""  #164 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #164 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #167 (line in Coconut source)
                rest = _coconut_sentinel  #167 (line in Coconut source)
                msg = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 2:  #167 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, FailH):  #167 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is FailH and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, FailH, 'FailH', 2)  #167 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_25[0]  #167 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_25[1]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_3 = True  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #167 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #167 (line in Coconut source)

                return Fail(rest, msg)  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_sentinel  #168 (line in Coconut source)
                start = _coconut_sentinel  #168 (line in Coconut source)
                feed = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("start" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, PartialH):  #168 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is PartialH and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, PartialH, 'PartialH', 1)  #168 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_feed = _coconut_match_temp_27[0]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                start = _coconut_match_set_name_start  #168 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #168 (line in Coconut source)

                return Many([], _coconut_base_compose(feed, (_coconut_partial(_after_header, start), 0, False)))  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #169 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #169 (line in Coconut source)
                start = _coconut_sentinel  #169 (line in Coconut source)
                rest = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("start" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, DoneH):  #169 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is DoneH and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, DoneH, 'DoneH', 2)  #169 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_29[1]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                start = _coconut_match_set_name_start  #169 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #169 (line in Coconut source)

                if rest:  #169 (line in Coconut source)
                    return _coconut_tail_call_of(start())(rest)  #169 (line in Coconut source)
                return Many([], start())  #169 (line in Coconut source)



        if _coconut_match_check_3 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_header:', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)




def _start(convert: _coconut.typing.Callable[[T.Any], Either], opts: DecodeOptions) -> (_coconut.typing.Callable[[_coconut.typing.Union[str, bytes]], Parser[T.Any]]):  #172 (line in Coconut source)
    return _coconut_partial(_feed, convert, opts, _matcher(f"(?:{_record_pattern(opts)})*"), b"")  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #172 (line in Coconut source)


def _feed(  #176 (line in Coconut source)
    convert: _coconut.typing.Callable[[T.Any], Either], opts: DecodeOptions, size: _coconut.typing.Callable[[bytes], int], before: bytes, piece: _coconut.typing.Union[str, bytes]  #177 (line in Coconut source)
    ) -> Parser[T.Any]:  #178 (line in Coconut source)
    bs = before + _bytes(piece)  #179 (line in Coconut source)
    end = size(bs) if piece else len(bs)  #180 (line in Coconut source)
    recs = _read(opts, bs[:end])  #181 (line in Coconut source)
    good = [convert(rec.x) for rec in recs if (isinstance)(rec, Right)]  #182 (line in Coconut source)
    malformed = [rec.x for rec in recs if (isinstance)(rec, Left)]  #183 (line in Coconut source)
    if malformed:  #184 (line in Coconut source)
        return Many(good, lambda more: Fail(bs + _bytes(more), malformed[0])) if good else Fail(bs, malformed[0])  #185 (line in Coconut source)
    return Many(good, _coconut_partial(_feed, convert, opts, size, bs[end:])) if piece else Done(good)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #176 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def decodeByName(tp: TypeForm[_coconut_typevar_A_5]) -> HeaderParser[Parser[_coconut_typevar_A_5]]:  #189 (line in Coconut source)
    """
    decodeByName :: FromNamedRecord a => HeaderParser (Parser a)
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWith)(defaultDecodeOptions, tp)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByName)  #189 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def decodeByNameWith(opts: DecodeOptions, tp: TypeForm[_coconut_typevar_A_6]) -> HeaderParser[Parser[_coconut_typevar_A_6]]:  #196 (line in Coconut source)
    """
    decodeByNameWith :: FromNamedRecord a => DecodeOptions -> HeaderParser (Parser a)
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWithP)(_coconut_partial(parseNamedRecord, tp), opts)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWith)  #196 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def decodeByNameWithP(convert: _coconut.typing.Callable[[NamedRecord], Either[str, _coconut_typevar_A_7]], opts: DecodeOptions) -> HeaderParser[Parser[_coconut_typevar_A_7]]:  #203 (line in Coconut source)
    """
    decodeByNameWithP :: (NamedRecord -> Parser a) -> DecodeOptions -> HeaderParser (Parser a)
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_then_records)(convert, opts, decodeHeaderWith(opts))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWithP)  #203 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    def _then_records(convert: T.Any, opts: DecodeOptions, parser: HeaderParser[bytes]) -> HeaderParser[Parser[T.Any]]:  #210 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #210 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(convert: T.Any, opts: DecodeOptions, parser: HeaderParser[bytes]) -> None:  #210 (line in Coconut source)
        if _coconut.isinstance(parser, FailH) or _coconut.isinstance(parser, PartialH) or _coconut.isinstance(parser, DoneH):  #210 (line in Coconut source)
            pass  #210 (line in Coconut source)
        else:  #210 (line in Coconut source)
            _coconut.match_must_be_total(parser)  #210 (line in Coconut source)

else:  #210 (line in Coconut source)
    @_coconut_match_params('3 convert, opts, parser', {"convert": 'T.Any', "opts": 'DecodeOptions', "parser": 'HeaderParser[bytes]', "return": 'HeaderParser[Parser[T.Any]]'})  #210 (line in Coconut source)
    def _then_records(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #210 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        if not _coconut_match_check_4:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #212 (line in Coconut source)
                rest = _coconut_sentinel  #212 (line in Coconut source)
                msg = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 3:  #212 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FailH):  #212 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is FailH and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, FailH, 'FailH', 2)  #212 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_31[0]  #212 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_31[1]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_4 = True  #212 (line in Coconut source)
            if _coconut_match_check_4:  #212 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #212 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #212 (line in Coconut source)

                return FailH(rest, msg)  #212 (line in Coconut source)

        if not _coconut_match_check_4:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_sentinel  #213 (line in Coconut source)
                convert = _coconut_sentinel  #213 (line in Coconut source)
                opts = _coconut_sentinel  #213 (line in Coconut source)
                feed = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #213 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, PartialH):  #213 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is PartialH and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, PartialH, 'PartialH', 1)  #213 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_feed = _coconut_match_temp_33[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_4 = True  #213 (line in Coconut source)
            if _coconut_match_check_4:  #213 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #213 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #213 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #213 (line in Coconut source)

                return PartialH(_coconut_base_compose(feed, (_coconut_partial(_then_records, convert, opts), 0, False)))  #213 (line in Coconut source)

        if not _coconut_match_check_4:  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #214 (line in Coconut source)
                convert = _coconut_sentinel  #214 (line in Coconut source)
                opts = _coconut_sentinel  #214 (line in Coconut source)
                names = _coconut_sentinel  #214 (line in Coconut source)
                rest = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #214 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, DoneH):  #214 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is DoneH and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, DoneH, 'DoneH', 2)  #214 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_35[0]  #214 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_35[1]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_4 = True  #214 (line in Coconut source)
            if _coconut_match_check_4:  #214 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #214 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #214 (line in Coconut source)
                names = _coconut_match_set_name_names  #214 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #214 (line in Coconut source)

                _coconut_where_start_0 = _start(lambda rec: convert(dict(zip(names, rec))), opts)  #215 (line in Coconut source)


# Encoding:


                return DoneH(names, _coconut_where_start_0(rest) if rest else Many([], _coconut_where_start_0))  #214 (line in Coconut source)


        if _coconut_match_check_4 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _then_records:', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




class _Records(Rope):  #221 (line in Coconut source)
    """Some records to write, as a Monoid that's quick to put together."""  #222 (line in Coconut source)
    __slots__ = ()  #223 (line in Coconut source)
    _empty = ()  #224 (line in Coconut source)

    def rows(self) -> T.List[T.Any]:  #226 (line in Coconut source)
        return ((list)(  #229 (line in Coconut source)
            (flatten)(  #228 (line in Coconut source)
            self.chunks())))  #227 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #232 (line in Coconut source)
        return type(self) is type(other) and self.rows() == other.rows()  #232 (line in Coconut source)


    def __hash__(self) -> int:  #234 (line in Coconut source)
        return hash(tuple(self.rows()))  #234 (line in Coconut source)


    def __repr__(self) -> str:  #236 (line in Coconut source)
        return f"<{type(self).__name__} {self.rows()!r}>"  #236 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #236 (line in Coconut source)

class Builder(_Records):  #239 (line in Coconut source)
    """
    newtype Builder a
    -- records to encode, which is a Monoid
    """  #243 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)


class NamedBuilder(_Records):  #247 (line in Coconut source)
    """
    newtype NamedBuilder a
    -- named records to encode, which is a Monoid
    """  #251 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)


def encodeRecord(x: T.Any) -> Builder:  #255 (line in Coconut source)
    """
    encodeRecord :: ToRecord a => a -> Builder a
    """  #258 (line in Coconut source)
    return Builder((x,))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRecord)  #255 (line in Coconut source)


def encodeNamedRecord(x: T.Any) -> NamedBuilder:  #262 (line in Coconut source)
    """
    encodeNamedRecord :: ToNamedRecord a => a -> NamedBuilder a
    """  #265 (line in Coconut source)
    return NamedBuilder((x,))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeNamedRecord)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def encode(builder: Builder) -> bytes:  #269 (line in Coconut source)
    """
    encode :: ToRecord a => Builder a -> ByteString
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(encodeWith)(defaultEncodeOptions, builder)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def encodeWith(opts: EncodeOptions, builder: Builder) -> bytes:  #276 (line in Coconut source)
    """
    encodeWith :: ToRecord a => EncodeOptions -> Builder a -> ByteString
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeWith)(opts, builder.rows())  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def encodeByName(names: Header, builder: NamedBuilder) -> bytes:  #283 (line in Coconut source)
    """
    encodeByName :: ToNamedRecord a => Header -> NamedBuilder a -> ByteString
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(encodeByNameWith)(defaultEncodeOptions, names, builder)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByName)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def encodeByNameWith(opts: EncodeOptions, names: Header, builder: NamedBuilder) -> bytes:  #290 (line in Coconut source)
    """
    encodeByNameWith :: ToNamedRecord a => EncodeOptions -> Header -> NamedBuilder a -> ByteString
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeByNameWith)(opts, names, builder.rows())  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByNameWith)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def encodeDefaultOrderedByName(builder: NamedBuilder, tp: T.Any=None) -> bytes:  #297 (line in Coconut source)
    """
    encodeDefaultOrderedByName :: (DefaultOrdered a, ToNamedRecord a) => NamedBuilder a -> ByteString
    -- (without any records, there's only a header if tp says what their type is)
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(encodeDefaultOrderedByNameWith)(defaultEncodeOptions, builder, tp)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByName)  #297 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def encodeDefaultOrderedByNameWith(opts: EncodeOptions, builder: NamedBuilder, tp: T.Any=None) -> bytes:  #305 (line in Coconut source)
    """
    encodeDefaultOrderedByNameWith :: (DefaultOrdered a, ToNamedRecord a) => EncodeOptions -> NamedBuilder a -> ByteString
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeDefaultOrderedByNameWith)(opts, builder.rows(), tp)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByNameWith)  #305 (line in Coconut source)


__all__ = [  #312 (line in Coconut source)
    "HeaderParser",  #313 (line in Coconut source)
    "FailH",  #314 (line in Coconut source)
    "PartialH",  #315 (line in Coconut source)
    "DoneH",  #316 (line in Coconut source)
    "decodeHeader",  #317 (line in Coconut source)
    "decodeHeaderWith",  #318 (line in Coconut source)
    "Parser",  #319 (line in Coconut source)
    "Fail",  #320 (line in Coconut source)
    "Many",  #321 (line in Coconut source)
    "Done",  #322 (line in Coconut source)
    "HasHeader",  #323 (line in Coconut source)
    "NoHeader",  #324 (line in Coconut source)
    "decode",  #325 (line in Coconut source)
    "decodeWith",  #326 (line in Coconut source)
    "decodeWithP",  #327 (line in Coconut source)
    "decodeByName",  #328 (line in Coconut source)
    "decodeByNameWith",  #329 (line in Coconut source)
    "decodeByNameWithP",  #330 (line in Coconut source)
    "Builder",  #331 (line in Coconut source)
    "NamedBuilder",  #332 (line in Coconut source)
    "encode",  #333 (line in Coconut source)
    "encodeWith",  #334 (line in Coconut source)
    "encodeRecord",  #335 (line in Coconut source)
    "encodeByName",  #336 (line in Coconut source)
    "encodeByNameWith",  #337 (line in Coconut source)
    "encodeDefaultOrderedByName",  #338 (line in Coconut source)
    "encodeDefaultOrderedByNameWith",  #339 (line in Coconut source)
    "encodeNamedRecord"]  #340 (line in Coconut source)
