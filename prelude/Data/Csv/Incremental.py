#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff8dc968

# Compiled with Coconut version 3.4.0-post_dev144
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import io as _io  #24 (line in Coconut source)
import re as _re  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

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
if TYPE_CHECKING:  #52 (line in Coconut source)
    class _coconut_type_first_HeaderParser(_coconut.type_first['HeaderParser']): pass  # pyright: ignore[reportMissingTypeArgument]  #52 (line in Coconut source)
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

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #62 (line in Coconut source)
                if _coconut.isinstance(self, FailH) or _coconut.isinstance(self, PartialH) or _coconut.isinstance(self, DoneH):  #62 (line in Coconut source)
                    pass  #62 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #62 (line in Coconut source)
            if _coconut.isinstance(self, FailH):  #64 (line in Coconut source)
                rest = self.rest  #64 (line in Coconut source)
                msg = self.msg  #64 (line in Coconut source)
                return FailH(rest, msg)  #64 (line in Coconut source)
            if _coconut.isinstance(self, PartialH):  #65 (line in Coconut source)
                feed = self.feed  #65 (line in Coconut source)
                return PartialH(_coconut_base_compose(feed, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #65 (line in Coconut source)
            if _coconut.isinstance(self, DoneH):  #66 (line in Coconut source)
                names = self.header  #66 (line in Coconut source)
                x = self.value  #66 (line in Coconut source)
                return DoneH(names, func(x))  #66 (line in Coconut source)


            raise _coconut.NotImplementedError  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #62 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #62 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #62 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
            if not _coconut_match_check_0:  #64 (line in Coconut source)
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
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #52 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HeaderParser = _coconut.class_named(_coconut_py_str('HeaderParser'))(_coconut_union_HeaderParser)  #52 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_tuple_FailH(_coconut.typing.Tuple['bytes', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        pass  #58 (line in Coconut source)
    class _coconut_data_fields_FailH(_coconut_type_first_HeaderParser, _coconut_data_tuple_FailH[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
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
    class _coconut_data_fields_FailH(_coconut.NamedTuple("FailH", [("rest", 'bytes'), ("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        rest: bytes  #58 (line in Coconut source)
        msg: str  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, msg,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'msg'))  #58 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_tuple_PartialH(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        pass  #59 (line in Coconut source)
    class _coconut_data_fields_PartialH(_coconut_type_first_HeaderParser, _coconut_data_tuple_PartialH[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('feed',)  #59 (line in Coconut source)
        def __new__(cls, feed: '_coconut.typing.Callable[[_coconut.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def feed(self) -> '_coconut.typing.Callable[[_coconut.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_PartialH(_coconut.NamedTuple("PartialH", [("feed", '_coconut.typing.Callable[[_coconut.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        feed: _coconut.typing.Callable[[_coconut.Union[str, bytes]], HeaderParser[_coconut_typevar_A_0]]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (feed,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('feed',))  #59 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_tuple_DoneH(_coconut.typing.Tuple['Header', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        pass  #60 (line in Coconut source)
    class _coconut_data_fields_DoneH(_coconut_type_first_HeaderParser, _coconut_data_tuple_DoneH[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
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
    class _coconut_data_fields_DoneH(_coconut.NamedTuple("DoneH", [("header", 'Header'), ("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        header: Header  #60 (line in Coconut source)
        value: _coconut_typevar_A_0  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (header, value,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('header', 'value'))  #60 (line in Coconut source)
if TYPE_CHECKING:  #52 (line in Coconut source)
    _coconut_never_type_HeaderParser: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_FailH[_coconut.typing.Any], _coconut_data_tuple_PartialH[_coconut.typing.Any], _coconut_data_tuple_DoneH[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #52 (line in Coconut source)
    HeaderParser: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_HeaderParser, FailH[_coconut_typevar_A_0], PartialH[_coconut_typevar_A_0], DoneH[_coconut_typevar_A_0]]  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_HeaderParser.__union_variants__ = (FailH, PartialH, DoneH)  #52 (line in Coconut source)
    _coconut_union_HeaderParser.__union__ = _coconut_union_HeaderParser  #52 (line in Coconut source)
    HeaderParser = _coconut_union_HeaderParser  #52 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_type_first_Parser(_coconut.type_first['Parser']): pass  # pyright: ignore[reportMissingTypeArgument]  #69 (line in Coconut source)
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

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #81 (line in Coconut source)
                if _coconut.isinstance(self, Fail) or _coconut.isinstance(self, Many) or _coconut.isinstance(self, Done):  #81 (line in Coconut source)
                    pass  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #81 (line in Coconut source)
            if _coconut.isinstance(self, Fail):  #83 (line in Coconut source)
                rest = self.rest  #83 (line in Coconut source)
                msg = self.msg  #83 (line in Coconut source)
                return Fail(rest, msg)  #83 (line in Coconut source)
            if _coconut.isinstance(self, Many):  #84 (line in Coconut source)
                _coconut_case_recs_0 = self.records  #84 (line in Coconut source)
                feed = self.feed  #84 (line in Coconut source)
                return Many(  #84 (line in Coconut source)
                    [(fmap)(func, rec) for rec in _coconut_case_recs_0], _coconut_base_compose(feed, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #85 (line in Coconut source)
            if _coconut.isinstance(self, Done):  #87 (line in Coconut source)
                _coconut_case_recs_1 = self.records  #87 (line in Coconut source)
                return Done([(fmap)(func, rec) for rec in _coconut_case_recs_1])  #87 (line in Coconut source)


            raise _coconut.NotImplementedError  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #81 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #81 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #81 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
            if not _coconut_match_check_1:  #83 (line in Coconut source)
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

                    return Many(  #84 (line in Coconut source)
                        [(fmap)(func, rec) for rec in recs], _coconut_base_compose(feed, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #85 (line in Coconut source)

            if not _coconut_match_check_1:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Done):  #87 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Done and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Done, 'Done', 1)  #87 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #87 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_recs = _coconut_match_temp_15[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_1 = True  #87 (line in Coconut source)
                if _coconut_match_check_1:  #87 (line in Coconut source)
                    recs = _coconut_match_set_name_recs  #87 (line in Coconut source)
                    func = _coconut_match_set_name_func  #87 (line in Coconut source)

                    return Done([(fmap)(func, rec) for rec in recs])  #87 (line in Coconut source)



            if _coconut_match_check_1 is False:  #81 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Parser = _coconut.class_named(_coconut_py_str('Parser'))(_coconut_union_Parser)  #69 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_tuple_Fail(_coconut.typing.Tuple['bytes', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
        pass  #77 (line in Coconut source)
    class _coconut_data_fields_Fail(_coconut_type_first_Parser, _coconut_data_tuple_Fail[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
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
    class _coconut_data_fields_Fail(_coconut.NamedTuple("Fail", [("rest", 'bytes'), ("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        rest: bytes  #77 (line in Coconut source)
        msg: str  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, msg,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'msg'))  #77 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_tuple_Many(_coconut.typing.Tuple['T.List[Either[str, _coconut_typevar_A_1]]', '_coconut.typing.Callable[[_coconut.Union[str, bytes]], Parser[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        pass  #78 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut_type_first_Parser, _coconut_data_tuple_Many[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __match_args__ = ('records', 'feed')  #78 (line in Coconut source)
        def __new__(cls, records: 'T.List[Either[str, _coconut_typevar_A_1]]', feed: '_coconut.typing.Callable[[_coconut.Union[str, bytes]], Parser[_coconut_typevar_A_1]]'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def records(self) -> 'T.List[Either[str, _coconut_typevar_A_1]]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def feed(self) -> '_coconut.typing.Callable[[_coconut.Union[str, bytes]], Parser[_coconut_typevar_A_1]]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.NamedTuple("Many", [("records", 'T.List[Either[str, _coconut_typevar_A_1]]'), ("feed", '_coconut.typing.Callable[[_coconut.Union[str, bytes]], Parser[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        records: T.List[Either[str, _coconut_typevar_A_1]]  #78 (line in Coconut source)
        feed: _coconut.typing.Callable[[_coconut.Union[str, bytes]], Parser[_coconut_typevar_A_1]]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (records, feed,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('records', 'feed'))  #78 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    class _coconut_data_tuple_Done(_coconut.typing.Tuple['T.List[Either[str, _coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
        pass  #79 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut_type_first_Parser, _coconut_data_tuple_Done[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
        __match_args__ = ('records',)  #79 (line in Coconut source)
        def __new__(cls, records: 'T.List[Either[str, _coconut_typevar_A_1]]'):  #79 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def records(self) -> 'T.List[Either[str, _coconut_typevar_A_1]]':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.NamedTuple("Done", [("records", 'T.List[Either[str, _coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        records: T.List[Either[str, _coconut_typevar_A_1]]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (records,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('records',))  #79 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    _coconut_never_type_Parser: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Fail[_coconut.typing.Any], _coconut_data_tuple_Many[_coconut.typing.Any], _coconut_data_tuple_Done[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #69 (line in Coconut source)
    Parser: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Parser, Fail[_coconut_typevar_A_1], Many[_coconut_typevar_A_1], Done[_coconut_typevar_A_1]]  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _coconut_union_Parser.__union_variants__ = (Fail, Many, Done)  #69 (line in Coconut source)
    _coconut_union_Parser.__union__ = _coconut_union_Parser  #69 (line in Coconut source)
    Parser = _coconut_union_Parser  #69 (line in Coconut source)

def _record_pattern(opts: DecodeOptions) -> str:  #90 (line in Coconut source)
    """
    A regular expression for a record with its line ending. (A carriage return
    at the end of what there is so far might be the first half of one.)
    """  #94 (line in Coconut source)
    _coconut_where_delim_0 = _re.escape(opts.decDelimiter)  #96 (line in Coconut source)
    _coconut_where_unquoted_0 = f"(?:(?!{_coconut_where_delim_0})[^\r\n])*"  #97 (line in Coconut source)
    _coconut_where_field_0 = f'(?:"[^"]*(?:""[^"]*)*"(?!"){_coconut_where_unquoted_0}|(?!"){_coconut_where_unquoted_0})'  #98 (line in Coconut source)


    return f"{_coconut_where_field_0}(?:{_coconut_where_delim_0}{_coconut_where_field_0})*(?:\r\n|\n|\r(?!\n|\\Z))"  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_pattern)  #90 (line in Coconut source)


def _matcher(pattern: str) -> _coconut.typing.Callable[[bytes], int]:  #101 (line in Coconut source)
    """How much of the start of some data matches a pattern (zero if it doesn't)."""  #102 (line in Coconut source)
    return _coconut_base_compose(_re.compile(pattern.encode()).match, ((lambda found: found.end() if found else 0), 0, False))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matcher)  #101 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _bytes(piece: _coconut.typing.Union[str, bytes]) -> bytes:  #106 (line in Coconut source)
    if (_coconut.isinstance)(piece, str):  #107 (line in Coconut source)
        return _coconut_tail_call_of(piece.encode)(errors="surrogateescape")  #107 (line in Coconut source)
    return bytes(piece)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #106 (line in Coconut source)


def _read(opts: DecodeOptions, bs: bytes) -> T.List[Either[str, T.List[str]]]:  #110 (line in Coconut source)
    return list(_records(opts, _io.StringIO(_text(bs), newline="")))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #110 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def decodeHeader() -> HeaderParser[bytes]:  #114 (line in Coconut source)
    """
    decodeHeader :: HeaderParser ByteString
    -- reads just a header, and gives the part of the input after it
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(decodeHeaderWith)(defaultDecodeOptions)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHeader)  #114 (line in Coconut source)


def decodeHeaderWith(opts: DecodeOptions) -> HeaderParser[bytes]:  #122 (line in Coconut source)
    """
    decodeHeaderWith :: DecodeOptions -> HeaderParser ByteString
    """  #125 (line in Coconut source)
    return PartialH(  #126 (line in Coconut source)
        _coconut_partial(_feed_header,  #127 (line in Coconut source)
            opts, _matcher(f"[\r\n]*(?![\r\n]|\\Z){_record_pattern(opts)}"), b""))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHeaderWith)  #122 (line in Coconut source)


def _feed_header(  #133 (line in Coconut source)
    opts: DecodeOptions,  #134 (line in Coconut source)
    size: _coconut.typing.Callable[[bytes], int],  #135 (line in Coconut source)
    before: bytes,  #136 (line in Coconut source)
    piece: _coconut.typing.Union[str, bytes]  #137 (line in Coconut source)
    ) -> HeaderParser[bytes]:  #138 (line in Coconut source)
    bs = before + _bytes(piece)  #139 (line in Coconut source)
    end = size(bs) if piece else len(bs)  #140 (line in Coconut source)
    if piece and not end:  #141 (line in Coconut source)
        return PartialH(_coconut_partial(_feed_header, opts, size, bs))  #142 (line in Coconut source)
    _coconut_case_match_to_0 = _read(opts, bs[:end])  #143 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #144 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #144 (line in Coconut source)
            _coconut_match_set_name_names = _coconut.unmatched  #144 (line in Coconut source)
            names = _coconut.unmatched  #144 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #144 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_0[0]  #144 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_16, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #144 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #144 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_17[0]  #144 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #144 (line in Coconut source)
        if _coconut_case_match_check_0:  #144 (line in Coconut source)
            names = _coconut_match_set_name_names  #144 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #144 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Right(names)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
        return DoneH(names, bs[end:])  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #146 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut.unmatched  #146 (line in Coconut source)
                msg = _coconut.unmatched  #146 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #146 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_0[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #146 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_19[0]  #146 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_case_match_check_0:  #146 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #146 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #146 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Left(msg)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
            return FailH(bs, msg)  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
        return FailH(bs, "parse error: there is no header")  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed_header)  #133 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_2], hasHeader: HeaderOption) -> Parser[_coconut_typevar_A_2]:  #152 (line in Coconut source)
    """
    decode :: FromRecord a => HasHeader -> Parser a
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(decodeWith)(defaultDecodeOptions, tp, hasHeader)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #152 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def decodeWith(  #159 (line in Coconut source)
    opts: DecodeOptions,  #160 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_3],  #161 (line in Coconut source)
    hasHeader: HeaderOption  #162 (line in Coconut source)
    ) -> Parser[_coconut_typevar_A_3]:  #163 (line in Coconut source)
    """
    decodeWith :: FromRecord a => DecodeOptions -> HasHeader -> Parser a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(decodeWithP)(_coconut_partial(parseRecord, tp), opts, hasHeader)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWith)  #159 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def decodeWithP(convert: _coconut.typing.Callable[[T.List[str]], Either[str, _coconut_typevar_A_4]], opts: DecodeOptions, hasHeader: HeaderOption) -> Parser[_coconut_typevar_A_4]:  #170 (line in Coconut source)
        """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> Parser a
    """  #170 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #170 (line in Coconut source)
            if _coconut.isinstance(hasHeader, _coconut.unhandled_data_type(HasHeader, 0)[0] or HasHeader) or _coconut.isinstance(hasHeader, _coconut.unhandled_data_type(NoHeader, 0)[0] or NoHeader):  #170 (line in Coconut source)
                pass  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(hasHeader)  #170 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, HasHeader, 'HasHeader', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NoHeader, 'NoHeader', 0)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(HasHeader, _coconut.typing.cast(HasHeader, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #179 (line in Coconut source)
        if _coconut.is_instance(hasHeader, _coconut_case_instance_0):  #179 (line in Coconut source)
            return _after_header(  #179 (line in Coconut source)
                _coconut_partial(_start, convert, opts), decodeHeaderWith(opts))  #180 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NoHeader, _coconut.typing.cast(NoHeader, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #182 (line in Coconut source)
        if _coconut.is_instance(hasHeader, _coconut_case_instance_1):  #182 (line in Coconut source)
            return Many([], _start(convert, opts))  #182 (line in Coconut source)


        raise _coconut.NotImplementedError  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('3 convert, opts, hasHeader', {"opts": 'DecodeOptions', "hasHeader": 'HeaderOption'})  #170 (line in Coconut source)
    def decodeWithP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
        """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> Parser a
    """  #170 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        if not _coconut_match_check_2:  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #179 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, HasHeader if TYPE_CHECKING or _coconut_type(HasHeader) is _coconut_type else _coconut_checkable(HasHeader)):  #179 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, HasHeader, 'HasHeader', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_2 = True  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #179 (line in Coconut source)
                        _coconut_match_check_2 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, HasHeader, 'HasHeader', 0, ())  #179 (line in Coconut source)
            if _coconut_match_check_2:  #179 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #179 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #179 (line in Coconut source)

                return _coconut_tail_call_of(_after_header)(_coconut_partial(  #179 (line in Coconut source)
                    _start, convert, opts), decodeHeaderWith(opts))  #180 (line in Coconut source)

        if not _coconut_match_check_2:  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #182 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #182 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, NoHeader if TYPE_CHECKING or _coconut_type(NoHeader) is _coconut_type else _coconut_checkable(NoHeader)):  #182 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, NoHeader, 'NoHeader', 0)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_2 = True  #182 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #182 (line in Coconut source)
                        _coconut_match_check_2 = None  #182 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, NoHeader, 'NoHeader', 0, ())  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #182 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #182 (line in Coconut source)

                return Many([], _start(convert, opts))  #182 (line in Coconut source)



        if not _coconut_match_check_2:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def decodeWithP[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #170 (line in Coconut source)




if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _after_header(start: _coconut.typing.Callable[[], (_coconut.typing.Callable[[_coconut.Union[str, bytes]], Parser[T.Any]])], parser: HeaderParser[bytes]) -> Parser[T.Any]:  #185 (line in Coconut source)
        """A Parser that reads a header first."""  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(parser, FailH) or _coconut.isinstance(parser, PartialH) or _coconut.isinstance(parser, DoneH):  #185 (line in Coconut source)
                pass  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(parser)  #185 (line in Coconut source)
        if _coconut.isinstance(parser, FailH):  #191 (line in Coconut source)
            _coconut_case_rest_0 = parser.rest  #191 (line in Coconut source)
            msg = parser.msg  #191 (line in Coconut source)
            return Fail(_coconut_case_rest_0, msg)  #191 (line in Coconut source)
        if _coconut.isinstance(parser, PartialH):  #192 (line in Coconut source)
            feed = parser.feed  #192 (line in Coconut source)
            return Many([], _coconut_base_compose(feed, (_coconut_partial(_after_header, start), 0, False)))  #192 (line in Coconut source)
        if _coconut.isinstance(parser, DoneH):  #193 (line in Coconut source)
            _coconut_case_rest_1 = parser.value  #193 (line in Coconut source)
            return start()(_coconut_case_rest_1) if _coconut_case_rest_1 else Many([], start())  #193 (line in Coconut source)


        raise _coconut.NotImplementedError  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('2 start, parser', {"start": '_coconut.typing.Callable[[], (_coconut.typing.Callable[[_coconut.Union[str, bytes]], Parser[T.Any]])]', "parser": 'HeaderParser[bytes]', "return": 'Parser[T.Any]'})  #185 (line in Coconut source)
    def _after_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """A Parser that reads a header first."""  #185 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_3:  #191 (line in Coconut source)
            if _coconut_match_args_len == 2:  #191 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, FailH):  #191 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is FailH and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, FailH, 'FailH', 2)  #191 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_25[0]  #191 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_25[1]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_3 = True  #191 (line in Coconut source)
            if _coconut_match_check_3:  #191 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #191 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #191 (line in Coconut source)

                return Fail(rest, msg)  #191 (line in Coconut source)

        if not _coconut_match_check_3:  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("start" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, PartialH):  #192 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is PartialH and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, PartialH, 'PartialH', 1)  #192 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_feed = _coconut_match_temp_27[0]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_3 = True  #192 (line in Coconut source)
            if _coconut_match_check_3:  #192 (line in Coconut source)
                start = _coconut_match_set_name_start  #192 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #192 (line in Coconut source)

                return Many([], _coconut_base_compose(feed, (_coconut_partial(_after_header, start), 0, False)))  #192 (line in Coconut source)

        if not _coconut_match_check_3:  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("start" not in _coconut_match_kwargs):  #193 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, DoneH):  #193 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is DoneH and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, DoneH, 'DoneH', 2)  #193 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_29[1]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_3 = True  #193 (line in Coconut source)
            if _coconut_match_check_3:  #193 (line in Coconut source)
                start = _coconut_match_set_name_start  #193 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #193 (line in Coconut source)

                if rest:  #193 (line in Coconut source)
                    return _coconut_tail_call_of(start())(rest)  #193 (line in Coconut source)
                return Many([], start())  #193 (line in Coconut source)



        if _coconut_match_check_3 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_header', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




def _start(  #196 (line in Coconut source)
    convert: _coconut.typing.Callable[[T.Any], Either],  #197 (line in Coconut source)
    opts: DecodeOptions) -> (  #198 (line in Coconut source)
    _coconut.typing.Callable[[_coconut.Union[str, bytes]], Parser[T.Any]]):  #199 (line in Coconut source)
    return _coconut_partial(_feed, convert, opts, _matcher(f"(?:{_record_pattern(opts)})*"), b"")  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #196 (line in Coconut source)


def _feed(  #203 (line in Coconut source)
    convert: _coconut.typing.Callable[[T.Any], Either],  #204 (line in Coconut source)
    opts: DecodeOptions,  #205 (line in Coconut source)
    size: _coconut.typing.Callable[[bytes], int],  #206 (line in Coconut source)
    before: bytes,  #207 (line in Coconut source)
    piece: _coconut.typing.Union[str, bytes]  #208 (line in Coconut source)
    ) -> Parser[T.Any]:  #209 (line in Coconut source)
    bs = before + _bytes(piece)  #210 (line in Coconut source)
    end = size(bs) if piece else len(bs)  #211 (line in Coconut source)
    recs = _read(opts, bs[:end])  #212 (line in Coconut source)
    good = [convert(rec.x) for rec in recs if (isinstance)(rec, Right)]  #213 (line in Coconut source)
    malformed = [rec.x for rec in recs if (isinstance)(rec, Left)]  #214 (line in Coconut source)
    if malformed:  #215 (line in Coconut source)
        return (  #216 (line in Coconut source)
            Many(good, lambda more: Fail(bs + _bytes(more), malformed[0]))  #217 (line in Coconut source)
            if good  #218 (line in Coconut source)
            else Fail(bs, malformed[0]))  #219 (line in Coconut source)
    return Many(good, _coconut_partial(_feed, convert, opts, size, bs[end:])) if piece else Done(good)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #203 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def decodeByName(tp: TypeForm[_coconut_typevar_A_5]) -> HeaderParser[Parser[_coconut_typevar_A_5]]:  #224 (line in Coconut source)
    """
    decodeByName :: FromNamedRecord a => HeaderParser (Parser a)
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWith)(defaultDecodeOptions, tp)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByName)  #224 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def decodeByNameWith(  #231 (line in Coconut source)
    opts: DecodeOptions,  #232 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6]  #233 (line in Coconut source)
    ) -> HeaderParser[Parser[_coconut_typevar_A_6]]:  #234 (line in Coconut source)
    """
    decodeByNameWith :: FromNamedRecord a => DecodeOptions -> HeaderParser (Parser a)
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWithP)(_coconut_partial(parseNamedRecord, tp), opts)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWith)  #231 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #241 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def decodeByNameWithP(  #241 (line in Coconut source)
    convert: _coconut.typing.Callable[[NamedRecord], Either[str, _coconut_typevar_A_7]],  #242 (line in Coconut source)
    opts: DecodeOptions  #243 (line in Coconut source)
    ) -> HeaderParser[Parser[_coconut_typevar_A_7]]:  #244 (line in Coconut source)
    """
    decodeByNameWithP :: (NamedRecord -> Parser a) -> DecodeOptions -> HeaderParser (Parser a)
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_then_records)(convert, opts, decodeHeaderWith(opts))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWithP)  #241 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    def _then_records(convert: T.Any, opts: DecodeOptions, parser: HeaderParser[bytes]) -> HeaderParser[Parser[T.Any]]:  #251 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #251 (line in Coconut source)
            if _coconut.isinstance(parser, FailH) or _coconut.isinstance(parser, PartialH) or _coconut.isinstance(parser, DoneH):  #251 (line in Coconut source)
                pass  #251 (line in Coconut source)
            else:  #251 (line in Coconut source)
                _coconut.match_must_be_total(parser)  #251 (line in Coconut source)
        if _coconut.isinstance(parser, FailH):  #257 (line in Coconut source)
            _coconut_case_rest_2 = parser.rest  #257 (line in Coconut source)
            msg = parser.msg  #257 (line in Coconut source)
            return FailH(_coconut_case_rest_2, msg)  #257 (line in Coconut source)
        if _coconut.isinstance(parser, PartialH):  #258 (line in Coconut source)
            feed = parser.feed  #258 (line in Coconut source)
            return PartialH(_coconut_base_compose(feed,  #258 (line in Coconut source)
                (_coconut_partial(_then_records, convert, opts), 0, False)))  #259 (line in Coconut source)
        if _coconut.isinstance(parser, DoneH):  #261 (line in Coconut source)
            names = parser.header  #261 (line in Coconut source)
            _coconut_case_rest_3 = parser.value  #261 (line in Coconut source)
            _coconut_where_start_0 = _start(lambda rec: convert(dict(zip(names, rec))), opts)  #264 (line in Coconut source)


            # Encoding:


            return DoneH(names, _coconut_where_start_0(_coconut_case_rest_3) if  #261 (line in Coconut source)
                _coconut_case_rest_3 else Many([], _coconut_where_start_0))  #262 (line in Coconut source)

        raise _coconut.NotImplementedError  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    @_coconut_match_params('3 convert, opts, parser', {"convert": 'T.Any', "opts": 'DecodeOptions', "parser": 'HeaderParser[bytes]', "return": 'HeaderParser[Parser[T.Any]]'})  #251 (line in Coconut source)
    def _then_records(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        if not _coconut_match_check_4:  #257 (line in Coconut source)
            if _coconut_match_args_len == 3:  #257 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FailH):  #257 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is FailH and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, FailH, 'FailH', 2)  #257 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_31[0]  #257 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_31[1]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_4 = True  #257 (line in Coconut source)
            if _coconut_match_check_4:  #257 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #257 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #257 (line in Coconut source)

                return FailH(rest, msg)  #257 (line in Coconut source)

        if not _coconut_match_check_4:  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #258 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, PartialH):  #258 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is PartialH and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, PartialH, 'PartialH', 1)  #258 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_feed = _coconut_match_temp_33[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_4 = True  #258 (line in Coconut source)
            if _coconut_match_check_4:  #258 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #258 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #258 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #258 (line in Coconut source)

                return PartialH(_coconut_base_compose(feed,  #258 (line in Coconut source)
                    (_coconut_partial(_then_records, convert, opts), 0, False)))  #259 (line in Coconut source)

        if not _coconut_match_check_4:  #261 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("convert" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                _coconut_match_set_name_convert = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[1]  #261 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, DoneH):  #261 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is DoneH and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, DoneH, 'DoneH', 2)  #261 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #261 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_35[0]  #261 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_35[1]  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_4 = True  #261 (line in Coconut source)
            if _coconut_match_check_4:  #261 (line in Coconut source)
                convert = _coconut_match_set_name_convert  #261 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #261 (line in Coconut source)
                names = _coconut_match_set_name_names  #261 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #261 (line in Coconut source)

                _coconut_where_start_0 = _start(lambda rec: convert(dict(zip(names, rec))), opts)  #264 (line in Coconut source)





                return DoneH(names,  #261 (line in Coconut source)
                    _coconut_where_start_0(rest) if rest else Many([], _coconut_where_start_0))  #262 (line in Coconut source)


        if _coconut_match_check_4 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _then_records', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




class _Records(Rope):  #270 (line in Coconut source)
    """Some records to write, as a Monoid that's quick to put together."""  #271 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _empty = ()  #273 (line in Coconut source)

    def rows(self) -> T.List[T.Any]:  #275 (line in Coconut source)
        return ((list)(  #278 (line in Coconut source)
            (flatten)(  #277 (line in Coconut source)
            self.chunks())))  #276 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #281 (line in Coconut source)
        return (type(self) is type(other) and self.rows() == other.rows())  #282 (line in Coconut source)


    def __hash__(self) -> int:  #285 (line in Coconut source)
        return hash(tuple(self.rows()))  #285 (line in Coconut source)


    def __repr__(self) -> str:  #287 (line in Coconut source)
        return f"<{type(self).__name__} {self.rows()!r}>"  #287 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #287 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #287 (line in Coconut source)

class Builder(_Records):  #290 (line in Coconut source)
    """
    newtype Builder a
    -- records to encode, which is a Monoid
    """  #294 (line in Coconut source)
    __slots__ = ()  #295 (line in Coconut source)


class NamedBuilder(_Records):  #298 (line in Coconut source)
    """
    newtype NamedBuilder a
    -- named records to encode, which is a Monoid
    """  #302 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)


def encodeRecord(x: T.Any) -> Builder:  #306 (line in Coconut source)
    """
    encodeRecord :: ToRecord a => a -> Builder a
    """  #309 (line in Coconut source)
    return Builder((x,))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRecord)  #306 (line in Coconut source)


def encodeNamedRecord(x: T.Any) -> NamedBuilder:  #313 (line in Coconut source)
    """
    encodeNamedRecord :: ToNamedRecord a => a -> NamedBuilder a
    """  #316 (line in Coconut source)
    return NamedBuilder((x,))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeNamedRecord)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def encode(builder: Builder) -> bytes:  #320 (line in Coconut source)
    """
    encode :: ToRecord a => Builder a -> ByteString
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(encodeWith)(defaultEncodeOptions, builder)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def encodeWith(opts: EncodeOptions, builder: Builder) -> bytes:  #327 (line in Coconut source)
    """
    encodeWith :: ToRecord a => EncodeOptions -> Builder a -> ByteString
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeWith)(opts, builder.rows())  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def encodeByName(names: Header, builder: NamedBuilder) -> bytes:  #334 (line in Coconut source)
    """
    encodeByName :: ToNamedRecord a => Header -> NamedBuilder a -> ByteString
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(encodeByNameWith)(defaultEncodeOptions, names, builder)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByName)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def encodeByNameWith(  #341 (line in Coconut source)
    opts: EncodeOptions,  #342 (line in Coconut source)
    names: Header,  #343 (line in Coconut source)
    builder: NamedBuilder  #344 (line in Coconut source)
    ) -> bytes:  #345 (line in Coconut source)
    """
    encodeByNameWith :: ToNamedRecord a => EncodeOptions -> Header -> NamedBuilder a -> ByteString
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeByNameWith)(opts, names, builder.rows())  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByNameWith)  #341 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def encodeDefaultOrderedByName(builder: NamedBuilder, tp: T.Any=None) -> bytes:  #352 (line in Coconut source)
    """
    encodeDefaultOrderedByName :: (DefaultOrdered a, ToNamedRecord a) => NamedBuilder a -> ByteString
    -- (without any records, there's only a header if tp says what their type is)
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(encodeDefaultOrderedByNameWith)(defaultEncodeOptions, builder, tp)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByName)  #352 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def encodeDefaultOrderedByNameWith(  #360 (line in Coconut source)
    opts: EncodeOptions,  #361 (line in Coconut source)
    builder: NamedBuilder,  #362 (line in Coconut source)
    tp: T.Any=None  #363 (line in Coconut source)
    ) -> bytes:  #364 (line in Coconut source)
    """
    encodeDefaultOrderedByNameWith :: (DefaultOrdered a, ToNamedRecord a) => EncodeOptions -> NamedBuilder a -> ByteString
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(_Csv.encodeDefaultOrderedByNameWith)(opts, builder.rows(), tp)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByNameWith)  #360 (line in Coconut source)


__all__ = [  #371 (line in Coconut source)
    "HeaderParser",  #372 (line in Coconut source)
    "FailH",  #373 (line in Coconut source)
    "PartialH",  #374 (line in Coconut source)
    "DoneH",  #375 (line in Coconut source)
    "decodeHeader",  #376 (line in Coconut source)
    "decodeHeaderWith",  #377 (line in Coconut source)
    "Parser",  #378 (line in Coconut source)
    "Fail",  #379 (line in Coconut source)
    "Many",  #380 (line in Coconut source)
    "Done",  #381 (line in Coconut source)
    "HasHeader",  #382 (line in Coconut source)
    "NoHeader",  #383 (line in Coconut source)
    "decode",  #384 (line in Coconut source)
    "decodeWith",  #385 (line in Coconut source)
    "decodeWithP",  #386 (line in Coconut source)
    "decodeByName",  #387 (line in Coconut source)
    "decodeByNameWith",  #388 (line in Coconut source)
    "decodeByNameWithP",  #389 (line in Coconut source)
    "Builder",  #390 (line in Coconut source)
    "NamedBuilder",  #391 (line in Coconut source)
    "encode",  #392 (line in Coconut source)
    "encodeWith",  #393 (line in Coconut source)
    "encodeRecord",  #394 (line in Coconut source)
    "encodeByName",  #395 (line in Coconut source)
    "encodeByNameWith",  #396 (line in Coconut source)
    "encodeDefaultOrderedByName",  #397 (line in Coconut source)
    "encodeDefaultOrderedByNameWith",  #398 (line in Coconut source)
    "encodeNamedRecord"]  #399 (line in Coconut source)
