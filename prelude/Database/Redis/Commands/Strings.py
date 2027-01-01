#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7bef902

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Strings.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Strings: values that are strings, numbers, or bits.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #8 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #8 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #9 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #9 (line in Coconut source)
from prelude.Database.Redis.Types import option  #9 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #9 (line in Coconut source)


class _coconut_union_SizeCondition(_coconut.union_base):  #12 (line in Coconut source)
    """
    data SizeCondition = CGT | CLT
    """  #15 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CGT], _coconut.typing.Type[CLT]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SizeCondition]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('CGT', 'CLT')  #12 (line in Coconut source)

    if TYPE_CHECKING:  #20 (line in Coconut source)
        def __encode__(self: SizeCondition) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #20 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #20 (line in Coconut source)
                if _coconut.isinstance(self, CGT) or _coconut.isinstance(self, CLT):  #20 (line in Coconut source)
                    pass  #20 (line in Coconut source)
                else:  #20 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #20 (line in Coconut source)
            if _coconut.isinstance(self, CGT):  #22 (line in Coconut source)
                return b"GT"  #22 (line in Coconut source)
            if _coconut.isinstance(self, CLT):  #23 (line in Coconut source)
                return b"LT"  #23 (line in Coconut source)


            raise _coconut.NotImplementedError  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #20 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #20 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #20 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #20 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #20 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #20 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #20 (line in Coconut source)
            if not _coconut_match_check_0:  #22 (line in Coconut source)
                if _coconut_match_args_len == 1:  #22 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #22 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, CGT):  #22 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is CGT and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, CGT, 'CGT', 0)  #22 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #22 (line in Coconut source)
                            if not _coconut_match_kwargs:  #22 (line in Coconut source)
                                _coconut_match_check_0 = True  #22 (line in Coconut source)
                if _coconut_match_check_0:  #22 (line in Coconut source)

                    return b"GT"  #22 (line in Coconut source)

            if not _coconut_match_check_0:  #23 (line in Coconut source)
                if _coconut_match_args_len == 1:  #23 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #23 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, CLT):  #23 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is CLT and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, CLT, 'CLT', 0)  #23 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #23 (line in Coconut source)
                            if not _coconut_match_kwargs:  #23 (line in Coconut source)
                                _coconut_match_check_0 = True  #23 (line in Coconut source)
                if _coconut_match_check_0:  #23 (line in Coconut source)

                    return b"LT"  #23 (line in Coconut source)



            if _coconut_match_check_0 is False:  #20 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #12 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SizeCondition = _coconut.class_named(_coconut_py_str('SizeCondition'))(_coconut_union_SizeCondition)  #12 (line in Coconut source)
class CGT(_coconut_union_SizeCondition, _coconut.collections.namedtuple("CGT", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

class CLT(_coconut_union_SizeCondition, _coconut.collections.namedtuple("CLT", ()), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ()  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    SizeCondition: _coconut.typing.TypeAlias = CGT | CLT  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_SizeCondition.__union_variants__ = (CGT, CLT)  #12 (line in Coconut source)
    _coconut_union_SizeCondition.__union__ = _coconut_union_SizeCondition  #12 (line in Coconut source)
    SizeCondition = _coconut_union_SizeCondition  #12 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def append(key: ByteString, value: ByteString) -> Returning[int]:  #26 (line in Coconut source)
    """
    append :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- append a value to a key
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["APPEND", key, value])  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #26 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def bitcount(key: ByteString) -> Returning[int]:  #34 (line in Coconut source)
    """
    bitcount :: RedisCtx m f => ByteString -> m (f Integer)
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["BITCOUNT", key])  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitcount)  #34 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def bitcountRange(key: ByteString, start: int, end: int) -> Returning[int]:  #41 (line in Coconut source)
    """
    bitcountRange :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f Integer)
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["BITCOUNT", key, start, end])  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitcountRange)  #41 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _bitop(op_: ByteString, ks: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #48 (line in Coconut source)
    """
    bitop :: RedisCtx m f => ByteString -> [ByteString] -> m (f Integer)
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["BITOP", op_, *ks])  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitop)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def bitopAnd(dst: ByteString, srcs: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #55 (line in Coconut source)
    """
    bitopAnd :: RedisCtx m f => ByteString -> [ByteString] -> m (f Integer)
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(_bitop)("AND", [dst, *srcs])  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitopAnd)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def bitopOr(dst: ByteString, srcs: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #62 (line in Coconut source)
    """
    bitopOr :: RedisCtx m f => ByteString -> [ByteString] -> m (f Integer)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(_bitop)("OR", [dst, *srcs])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitopOr)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def bitopXor(dst: ByteString, srcs: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #69 (line in Coconut source)
    """
    bitopXor :: RedisCtx m f => ByteString -> [ByteString] -> m (f Integer)
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_bitop)("XOR", [dst, *srcs])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitopXor)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def bitopNot(dst: ByteString, src: ByteString) -> Returning[int]:  #76 (line in Coconut source)
    """
    bitopNot :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(_bitop)("NOT", [dst, src])  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitopNot)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def bitpos(key: ByteString, bit: int, start: int, end: int) -> Returning[int]:  #83 (line in Coconut source)
    """
    bitpos :: RedisCtx m f => ByteString -> Integer -> Integer -> Integer -> m (f Integer)
    -- find first bit set or clear in a string
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["BITPOS", key, bit, start, end])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitpos)  #83 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def bitposOpts(key: ByteString, bit: int, opts: BitposOpts) -> Returning[int]:  #91 (line in Coconut source)
        """
    bitposOpts :: RedisCtx m f => ByteString -> Integer -> BitposOpts -> m (f Integer)
    -- return the position of the first bit set to 1 or 0 in a string
    """  #91 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #91 (line in Coconut source)
            if _coconut.isinstance(opts, _coconut.unhandled_data_type(BitposOptsStart, 1)[0] or BitposOptsStart) or _coconut.isinstance(opts, _coconut.unhandled_data_type(BitposOptsStartEnd, 3)[0] or BitposOptsStartEnd):  #91 (line in Coconut source)
                pass  #91 (line in Coconut source)
            else:  #91 (line in Coconut source)
                _coconut.match_must_be_total(opts)  #91 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, BitposOptsStart, 'BitposOptsStart', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, BitposOptsStartEnd, 'BitposOptsStartEnd', 3)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        if _coconut.isinstance(opts, BitposOptsStart):  #97 (line in Coconut source)
            _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(BitposOptsStart)(opts))[0]  #97 (line in Coconut source)
            return sendRequest(  #97 (line in Coconut source)
                int, ["BITPOS", key, bit, _coconut_case_start_0])  #98 (line in Coconut source)
        if _coconut.isinstance(opts, BitposOptsStartEnd):  #100 (line in Coconut source)
            _coconut_case_start_1 = _coconut.data_fields_tuple(_coconut.fields_of(BitposOptsStartEnd)(opts))[0]  #100 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(BitposOptsStartEnd)(opts))[1]  #100 (line in Coconut source)
            unit = _coconut.data_fields_tuple(_coconut.fields_of(BitposOptsStartEnd)(opts))[2]  #100 (line in Coconut source)
            return sendRequest(int, ["BITPOS", key, bit, _coconut_case_start_1, end, *option(unit)])  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('3 key, bit, opts', {"key": 'ByteString', "bit": 'int', "opts": 'BitposOpts', "return": 'Returning[int]'})  #91 (line in Coconut source)
    def bitposOpts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    bitposOpts :: RedisCtx m f => ByteString -> Integer -> BitposOpts -> m (f Integer)
    -- return the position of the first bit set to 1 or 0 in a string
    """  #91 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not _coconut_match_check_1:  #97 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("bit" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_set_name_bit = _coconut_match_args[1]  #97 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, BitposOptsStart):  #97 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, BitposOptsStart, 'BitposOptsStart', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_5[0]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #97 (line in Coconut source)
                        _coconut_match_check_1 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, BitposOptsStart, 'BitposOptsStart', 1, ())  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                key = _coconut_match_set_name_key  #97 (line in Coconut source)
                bit = _coconut_match_set_name_bit  #97 (line in Coconut source)
                start = _coconut_match_set_name_start  #97 (line in Coconut source)

                return _coconut_tail_call_of(sendRequest)(  #97 (line in Coconut source)
                    int, ["BITPOS", key, bit, start])  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("bit" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_set_name_bit = _coconut_match_args[1]  #100 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, BitposOptsStartEnd):  #100 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, BitposOptsStartEnd, 'BitposOptsStartEnd', 3)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_7[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_7[1]  #100 (line in Coconut source)
                        _coconut_match_set_name_unit = _coconut_match_temp_7[2]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #100 (line in Coconut source)
                        _coconut_match_check_1 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, BitposOptsStartEnd, 'BitposOptsStartEnd', 3, ())  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                key = _coconut_match_set_name_key  #100 (line in Coconut source)
                bit = _coconut_match_set_name_bit  #100 (line in Coconut source)
                start = _coconut_match_set_name_start  #100 (line in Coconut source)
                end = _coconut_match_set_name_end  #100 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #100 (line in Coconut source)

                return _coconut_tail_call_of(sendRequest)(int, ["BITPOS", key, bit, start, end, *option(unit)])  #101 (line in Coconut source)



        if not _coconut_match_check_1:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bitposOpts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #91 (line in Coconut source)




class _coconut_union_BitposOpts(_coconut.union_base):  #104 (line in Coconut source)
    """
    data BitposOpts = BitposOptsStart Integer | BitposOptsStartEnd Integer Integer
        (Maybe BitposType)
    """  #108 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BitposOptsStart], _coconut.typing.Type[BitposOptsStartEnd]], ...]]'  #104 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BitposOpts]]'  #104 (line in Coconut source)
    else:  #104 (line in Coconut source)
        _coconut_union_variants = ('BitposOptsStart', 'BitposOptsStartEnd')  #104 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_BitposOpts = _coconut.class_named(_coconut_py_str('BitposOpts'))(_coconut_union_BitposOpts)  #104 (line in Coconut source)
class BitposOptsStart(_coconut_union_BitposOpts, _coconut.NamedTuple("BitposOptsStart", [("start", 'int')]), _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('start',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        start: int  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start',))  #109 (line in Coconut source)
class BitposOptsStartEnd(_coconut_union_BitposOpts, _coconut.NamedTuple("BitposOptsStartEnd", [("start", 'int'), ("end", 'int'), ("unit", 'Maybe[BitposType]')]), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('start', 'end', 'unit')  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        start: int  #110 (line in Coconut source)
        end: int  #110 (line in Coconut source)
        unit: Maybe[BitposType]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, unit,) = _coconut.data_field_getters(3)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'unit'))  #110 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    BitposOpts: _coconut.typing.TypeAlias = BitposOptsStart | BitposOptsStartEnd  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    _coconut_union_BitposOpts.__union_variants__ = (BitposOptsStart, BitposOptsStartEnd)  #104 (line in Coconut source)
    _coconut_union_BitposOpts.__union__ = _coconut_union_BitposOpts  #104 (line in Coconut source)
    BitposOpts = _coconut_union_BitposOpts  #104 (line in Coconut source)

class _coconut_union_BitposType(_coconut.union_base):  #113 (line in Coconut source)
    """
    data BitposType = Byte | Bit
    """  #116 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Byte], _coconut.typing.Type[Bit]], ...]]'  #113 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BitposType]]'  #113 (line in Coconut source)
    else:  #113 (line in Coconut source)
        _coconut_union_variants = ('Byte', 'Bit')  #113 (line in Coconut source)

    if TYPE_CHECKING:  #121 (line in Coconut source)
        def __encode__(self: BitposType) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #121 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #121 (line in Coconut source)
                if _coconut.isinstance(self, Byte) or _coconut.isinstance(self, Bit):  #121 (line in Coconut source)
                    pass  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #121 (line in Coconut source)
            if _coconut.isinstance(self, Byte):  #123 (line in Coconut source)
                return b"BYTE"  #123 (line in Coconut source)
            if _coconut.isinstance(self, Bit):  #124 (line in Coconut source)
                return b"BIT"  #124 (line in Coconut source)


            raise _coconut.NotImplementedError  #121 (line in Coconut source)
    else:  #121 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #121 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #121 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #121 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #121 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
            if not _coconut_match_check_2:  #123 (line in Coconut source)
                if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #123 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Byte):  #123 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Byte and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, Byte, 'Byte', 0)  #123 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_2 = True  #123 (line in Coconut source)
                if _coconut_match_check_2:  #123 (line in Coconut source)

                    return b"BYTE"  #123 (line in Coconut source)

            if not _coconut_match_check_2:  #124 (line in Coconut source)
                if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #124 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Bit):  #124 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Bit and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Bit, 'Bit', 0)  #124 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_2 = True  #124 (line in Coconut source)
                if _coconut_match_check_2:  #124 (line in Coconut source)

                    return b"BIT"  #124 (line in Coconut source)



            if _coconut_match_check_2 is False:  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #113 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_BitposType = _coconut.class_named(_coconut_py_str('BitposType'))(_coconut_union_BitposType)  #113 (line in Coconut source)
class Byte(_coconut_union_BitposType, _coconut.collections.namedtuple("Byte", ()), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ()  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

class Bit(_coconut_union_BitposType, _coconut.collections.namedtuple("Bit", ()), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ()  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    BitposType: _coconut.typing.TypeAlias = Byte | Bit  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    _coconut_union_BitposType.__union_variants__ = (Byte, Bit)  #113 (line in Coconut source)
    _coconut_union_BitposType.__union__ = _coconut_union_BitposType  #113 (line in Coconut source)
    BitposType = _coconut_union_BitposType  #113 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def decr(key: ByteString) -> Returning[int]:  #127 (line in Coconut source)
    """
    decr :: RedisCtx m f => ByteString -> m (f Integer)
    -- decrement the integer value of a key by one
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["DECR", key])  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decr)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def decrby(key: ByteString, decrement: int) -> Returning[int]:  #135 (line in Coconut source)
    """
    decrby :: RedisCtx m f => ByteString -> Integer -> m (f Integer)
    -- decrement the integer value of a key by the given number
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["DECRBY", key, decrement])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decrby)  #135 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def delex(key: ByteString) -> Returning[bool]:  #143 (line in Coconut source)
    """
    delex :: RedisCtx m f => ByteString -> m (f Bool)
    -- conditionally removes the specified key based on value or hash digest
    --  comparison
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["DELEX", key])  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delex)  #143 (line in Coconut source)


class _coconut_union_DelexCondition(_coconut.union_base):  #152 (line in Coconut source)
    """
    data DelexCondition = DelexIfEq ByteString | DelexIfNe ByteString |
        DelexIfDigestEq ByteString | DelexIfDigestNe ByteString
    """  #156 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    if TYPE_CHECKING:  #152 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DelexIfEq], _coconut.typing.Type[DelexIfNe], _coconut.typing.Type[DelexIfDigestEq], _coconut.typing.Type[DelexIfDigestNe]], ...]]'  #152 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DelexCondition]]'  #152 (line in Coconut source)
    else:  #152 (line in Coconut source)
        _coconut_union_variants = ('DelexIfEq', 'DelexIfNe', 'DelexIfDigestEq', 'DelexIfDigestNe')  #152 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DelexCondition = _coconut.class_named(_coconut_py_str('DelexCondition'))(_coconut_union_DelexCondition)  #152 (line in Coconut source)
class DelexIfEq(_coconut_union_DelexCondition, _coconut.NamedTuple("DelexIfEq", [("x", 'ByteString')]), _coconut.union_variant):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('x',)  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        x: ByteString  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #157 (line in Coconut source)
class DelexIfNe(_coconut_union_DelexCondition, _coconut.NamedTuple("DelexIfNe", [("x", 'ByteString')]), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('x',)  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        x: ByteString  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #158 (line in Coconut source)
class DelexIfDigestEq(_coconut_union_DelexCondition, _coconut.NamedTuple("DelexIfDigestEq", [("x", 'ByteString')]), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('x',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        x: ByteString  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #159 (line in Coconut source)
class DelexIfDigestNe(_coconut_union_DelexCondition, _coconut.NamedTuple("DelexIfDigestNe", [("x", 'ByteString')]), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('x',)  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        x: ByteString  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #160 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    DelexCondition: _coconut.typing.TypeAlias = DelexIfEq | DelexIfNe | DelexIfDigestEq | DelexIfDigestNe  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    _coconut_union_DelexCondition.__union_variants__ = (DelexIfEq, DelexIfNe, DelexIfDigestEq, DelexIfDigestNe)  #152 (line in Coconut source)
    _coconut_union_DelexCondition.__union__ = _coconut_union_DelexCondition  #152 (line in Coconut source)
    DelexCondition = _coconut_union_DelexCondition  #152 (line in Coconut source)

if TYPE_CHECKING:  #163 (line in Coconut source)
    def _delexConditionToArgs(condition: DelexCondition) -> T.List[T.Any]:  #163 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #163 (line in Coconut source)
            if _coconut.isinstance(condition, DelexIfEq) or _coconut.isinstance(condition, DelexIfNe) or _coconut.isinstance(condition, DelexIfDigestEq) or _coconut.isinstance(condition, DelexIfDigestNe):  #163 (line in Coconut source)
                pass  #163 (line in Coconut source)
            else:  #163 (line in Coconut source)
                _coconut.match_must_be_total(condition)  #163 (line in Coconut source)
        if _coconut.isinstance(condition, DelexIfEq):  #165 (line in Coconut source)
            _coconut_case_value_0 = condition.x  #165 (line in Coconut source)
            return ["IFEQ", _coconut_case_value_0]  #165 (line in Coconut source)
        if _coconut.isinstance(condition, DelexIfNe):  #166 (line in Coconut source)
            _coconut_case_value_1 = condition.x  #166 (line in Coconut source)
            return ["IFNE", _coconut_case_value_1]  #166 (line in Coconut source)
        if _coconut.isinstance(condition, DelexIfDigestEq):  #167 (line in Coconut source)
            _coconut_case_digestValue_0 = condition.x  #167 (line in Coconut source)
            return ["IFDEQ", _coconut_case_digestValue_0]  #167 (line in Coconut source)
        if _coconut.isinstance(condition, DelexIfDigestNe):  #168 (line in Coconut source)
            _coconut_case_digestValue_1 = condition.x  #168 (line in Coconut source)
            return ["IFDNE", _coconut_case_digestValue_1]  #168 (line in Coconut source)


        raise _coconut.NotImplementedError  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    @_coconut_match_params('1 condition', {"condition": 'DelexCondition', "return": 'T.List[T.Any]'})  #163 (line in Coconut source)
    def _delexConditionToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        if not _coconut_match_check_3:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, DelexIfEq):  #165 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is DelexIfEq and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, DelexIfEq, 'DelexIfEq', 1)  #165 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_13[0]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_3 = True  #165 (line in Coconut source)
            if _coconut_match_check_3:  #165 (line in Coconut source)
                value = _coconut_match_set_name_value  #165 (line in Coconut source)

                return ["IFEQ", value]  #165 (line in Coconut source)

        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DelexIfNe):  #166 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is DelexIfNe and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, DelexIfNe, 'DelexIfNe', 1)  #166 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_15[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
            if _coconut_match_check_3:  #166 (line in Coconut source)
                value = _coconut_match_set_name_value  #166 (line in Coconut source)

                return ["IFNE", value]  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, DelexIfDigestEq):  #167 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is DelexIfDigestEq and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, DelexIfDigestEq, 'DelexIfDigestEq', 1)  #167 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_digestValue = _coconut_match_temp_17[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_3 = True  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)
                digestValue = _coconut_match_set_name_digestValue  #167 (line in Coconut source)

                return ["IFDEQ", digestValue]  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, DelexIfDigestNe):  #168 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is DelexIfDigestNe and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, DelexIfDigestNe, 'DelexIfDigestNe', 1)  #168 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_digestValue = _coconut_match_temp_19[0]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                digestValue = _coconut_match_set_name_digestValue  #168 (line in Coconut source)

                return ["IFDNE", digestValue]  #168 (line in Coconut source)



        if _coconut_match_check_3 is False:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _delexConditionToArgs', _coconut_match_args, _coconut_match_kwargs)  #163 (line in Coconut source)




@_coconut_tco  #171 (line in Coconut source)
def delexWhen(key: ByteString, condition: DelexCondition) -> Returning[bool]:  #171 (line in Coconut source)
    """
    delexWhen :: RedisCtx m f => ByteString -> DelexCondition -> m (f Bool)
    -- conditionally removes the specified key based on value or hash digest
    --  comparison
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["DELEX", key, *_delexConditionToArgs(condition)])  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delexWhen)  #171 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def digest(key: ByteString) -> Returning[Maybe[bytes]]:  #180 (line in Coconut source)
    """
    digest :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- returns the hash digest of a string value
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["DIGEST", key])  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digest)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def get(key: ByteString) -> Returning[Maybe[bytes]]:  #188 (line in Coconut source)
    """
    get :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- get the value of a key
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["GET", key])  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def getbit(key: ByteString, offset: int) -> Returning[int]:  #196 (line in Coconut source)
    """
    getbit :: RedisCtx m f => ByteString -> Integer -> m (f Integer)
    -- returns the bit value at offset in the string value stored at key
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["GETBIT", key, offset])  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getbit)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def getdel(key: ByteString) -> Returning[Maybe[bytes]]:  #204 (line in Coconut source)
    """
    getdel :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- returns the string value of a key after deleting the key
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["GETDEL", key])  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getdel)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def getex(key: ByteString) -> Returning[Maybe[bytes]]:  #212 (line in Coconut source)
    """
    getex :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- returns the string value of a key after setting its expiration time
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(getexOpts)(key, defaultGetExOpts)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getex)  #212 (line in Coconut source)


class _coconut_union_IncrexExpiration(_coconut.union_base):  #220 (line in Coconut source)
    """
    data IncrexExpiration = IncrexSeconds Integer | IncrexMilliseconds Integer |
        IncrexUnixSeconds Integer | IncrexUnixMilliseconds Integer | IncrexPersist
    """  #224 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[IncrexSeconds], _coconut.typing.Type[IncrexMilliseconds], _coconut.typing.Type[IncrexUnixSeconds], _coconut.typing.Type[IncrexUnixMilliseconds], _coconut.typing.Type[IncrexPersist]], ...]]'  #220 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IncrexExpiration]]'  #220 (line in Coconut source)
    else:  #220 (line in Coconut source)
        _coconut_union_variants = ('IncrexSeconds', 'IncrexMilliseconds', 'IncrexUnixSeconds', 'IncrexUnixMilliseconds', 'IncrexPersist')  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IncrexExpiration = _coconut.class_named(_coconut_py_str('IncrexExpiration'))(_coconut_union_IncrexExpiration)  #220 (line in Coconut source)
class IncrexSeconds(_coconut_union_IncrexExpiration, _coconut.NamedTuple("IncrexSeconds", [("x", 'int')]), _coconut.union_variant):  #225 (line in Coconut source)
    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('x',)  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        x: int  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #225 (line in Coconut source)
class IncrexMilliseconds(_coconut_union_IncrexExpiration, _coconut.NamedTuple("IncrexMilliseconds", [("x", 'int')]), _coconut.union_variant):  #226 (line in Coconut source)
    __slots__ = ()  #226 (line in Coconut source)
    _coconut_is_data = True  #226 (line in Coconut source)
    __match_args__ = ('x',)  #226 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #226 (line in Coconut source)
    def __eq__(self, other):  #226 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #226 (line in Coconut source)
    def __hash__(self):  #226 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #226 (line in Coconut source)
    if not TYPE_CHECKING:  #226 (line in Coconut source)
        x: int  #226 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #226 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #226 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #226 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #226 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #226 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #226 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #226 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #226 (line in Coconut source)
class IncrexUnixSeconds(_coconut_union_IncrexExpiration, _coconut.NamedTuple("IncrexUnixSeconds", [("x", 'int')]), _coconut.union_variant):  #227 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('x',)  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        x: int  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #227 (line in Coconut source)
class IncrexUnixMilliseconds(_coconut_union_IncrexExpiration, _coconut.NamedTuple("IncrexUnixMilliseconds", [("x", 'int')]), _coconut.union_variant):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('x',)  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        x: int  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #228 (line in Coconut source)
class IncrexPersist(_coconut_union_IncrexExpiration, _coconut.collections.namedtuple("IncrexPersist", ()), _coconut.union_variant):  #229 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ()  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)



if TYPE_CHECKING:  #220 (line in Coconut source)
    IncrexExpiration: _coconut.typing.TypeAlias = IncrexSeconds | IncrexMilliseconds | IncrexUnixSeconds | IncrexUnixMilliseconds | IncrexPersist  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    _coconut_union_IncrexExpiration.__union_variants__ = (IncrexSeconds, IncrexMilliseconds, IncrexUnixSeconds, IncrexUnixMilliseconds, IncrexPersist)  #220 (line in Coconut source)
    _coconut_union_IncrexExpiration.__union__ = _coconut_union_IncrexExpiration  #220 (line in Coconut source)
    IncrexExpiration = _coconut_union_IncrexExpiration  #220 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #232 (line in Coconut source)
if TYPE_CHECKING:  #232 (line in Coconut source)
    class _coconut_data_fields_IncrexOpts(_coconut.typing.Tuple['Maybe[T.Any]', 'Maybe[T.Any]', 'bool', 'Maybe[IncrexExpiration]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #232 (line in Coconut source)
        __match_args__ = ('increxLowerBound', 'increxUpperBound', 'increxSaturate', 'increxExpiration', 'increxExpirationIfNotExists')  #232 (line in Coconut source)
        def __new__(cls,  #232 (line in Coconut source)
            increxLowerBound: 'Maybe[T.Any]',  #233 (line in Coconut source)
            increxUpperBound: 'Maybe[T.Any]',  #234 (line in Coconut source)
            increxSaturate: 'bool',  #235 (line in Coconut source)
            increxExpiration: 'Maybe[IncrexExpiration]',  #236 (line in Coconut source)
            increxExpirationIfNotExists: 'bool') -> 'IncrexOpts[_coconut.typing.Any]':  #237 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
        @_coconut.property  #232 (line in Coconut source)
        def increxLowerBound(self) -> 'Maybe[T.Any]':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
        @_coconut.property  #232 (line in Coconut source)
        def increxUpperBound(self) -> 'Maybe[T.Any]':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
        @_coconut.property  #232 (line in Coconut source)
        def increxSaturate(self) -> 'bool':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
        @_coconut.property  #232 (line in Coconut source)
        def increxExpiration(self) -> 'Maybe[IncrexExpiration]':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
        @_coconut.property  #232 (line in Coconut source)
        def increxExpirationIfNotExists(self) -> 'bool':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    class _coconut_data_fields_IncrexOpts(_coconut.NamedTuple("IncrexOpts", [("increxLowerBound", 'Maybe[T.Any]'), ("increxUpperBound", 'Maybe[T.Any]'), ("increxSaturate", 'bool'), ("increxExpiration", 'Maybe[IncrexExpiration]'), ("increxExpirationIfNotExists", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #232 (line in Coconut source)
        __slots__ = ()  #232 (line in Coconut source)
class IncrexOpts(_coconut_data_fields_IncrexOpts[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #232 (line in Coconut source)
    """
    data IncrexOpts = IncrexOpts {..}
    """  #241 (line in Coconut source)


    #: defaultIncrexOpts :: IncrexOpts
    __slots__ = ()  #232 (line in Coconut source)
    _coconut_is_data = True  #232 (line in Coconut source)
    __match_args__ = ('increxLowerBound', 'increxUpperBound', 'increxSaturate', 'increxExpiration', 'increxExpirationIfNotExists')  #232 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #232 (line in Coconut source)
    def __eq__(self, other):  #232 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #232 (line in Coconut source)
    def __hash__(self):  #232 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        increxLowerBound: Maybe[T.Any]  #232 (line in Coconut source)
        increxUpperBound: Maybe[T.Any]  #232 (line in Coconut source)
        increxSaturate: bool  #232 (line in Coconut source)
        increxExpiration: Maybe[IncrexExpiration]  #232 (line in Coconut source)
        increxExpirationIfNotExists: bool  #232 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #232 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #232 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #232 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #232 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #232 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #232 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (increxLowerBound, increxUpperBound, increxSaturate, increxExpiration, increxExpirationIfNotExists,) = _coconut.data_field_getters(5)  #232 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #232 (line in Coconut source)
    def __new__(cls,  #232 (line in Coconut source)
        increxLowerBound: Maybe[T.Any]=nothing,  #233 (line in Coconut source)
        increxUpperBound: Maybe[T.Any]=nothing,  #234 (line in Coconut source)
        increxSaturate: bool=False,  #235 (line in Coconut source)
        increxExpiration: Maybe[IncrexExpiration]=nothing,  #236 (line in Coconut source)
        increxExpirationIfNotExists: bool=False) -> 'IncrexOpts[_coconut.typing.Any]':  #237 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (increxLowerBound, increxUpperBound, increxSaturate, increxExpiration, increxExpirationIfNotExists))  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #232 (line in Coconut source)
        _field_defaults = {"increxLowerBound": __new__.__defaults__[0], "increxUpperBound": __new__.__defaults__[1], "increxSaturate": __new__.__defaults__[2], "increxExpiration": __new__.__defaults__[3], "increxExpirationIfNotExists": __new__.__defaults__[4]}  #232 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('increxLowerBound', 'increxUpperBound', 'increxSaturate', 'increxExpiration', 'increxExpirationIfNotExists'))  #232 (line in Coconut source)

defaultIncrexOpts: IncrexOpts[T.Any] = IncrexOpts()  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def increx(key: ByteString) -> Returning[(_coconut.typing.Tuple[int, int])]:  #248 (line in Coconut source)
    """
    increx :: RedisCtx m f => ByteString -> m (f (Integer, Integer))
    -- increments the numeric value of a key by one and optionally updates its
    --  expiration
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(increxOpts)(key, defaultIncrexOpts)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(increx)  #248 (line in Coconut source)


def _increxCommonArgs(opts: IncrexOpts[T.Any]) -> T.List[T.Any]:  #257 (line in Coconut source)
    return [*option(opts.increxLowerBound, "LBOUND"),  #258 (line in Coconut source)
        *option(opts.increxUpperBound, "UBOUND"),  #259 (line in Coconut source)
        *flag(opts.increxSaturate, "SATURATE"),  #260 (line in Coconut source)
        *maybe([], increxExpirationToArgs, opts.increxExpiration),  #261 (line in Coconut source)
        *flag(opts.increxExpirationIfNotExists, "ENX")]  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_increxCommonArgs)  #257 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    def increxExpirationToArgs(expiration: IncrexExpiration) -> T.List[T.Any]:  #266 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #266 (line in Coconut source)
            if _coconut.isinstance(expiration, IncrexSeconds) or _coconut.isinstance(expiration, IncrexMilliseconds) or _coconut.isinstance(expiration, IncrexUnixSeconds) or _coconut.isinstance(expiration, IncrexUnixMilliseconds) or _coconut.isinstance(expiration, IncrexPersist):  #266 (line in Coconut source)
                pass  #266 (line in Coconut source)
            else:  #266 (line in Coconut source)
                _coconut.match_must_be_total(expiration)  #266 (line in Coconut source)
        if _coconut.isinstance(expiration, IncrexSeconds):  #268 (line in Coconut source)
            _coconut_case_seconds_0 = expiration.x  #268 (line in Coconut source)
            return ["EX", _coconut_case_seconds_0]  #268 (line in Coconut source)
        if _coconut.isinstance(expiration, IncrexMilliseconds):  #269 (line in Coconut source)
            _coconut_case_milliseconds_0 = expiration.x  #269 (line in Coconut source)
            return ["PX", _coconut_case_milliseconds_0]  #269 (line in Coconut source)
        if _coconut.isinstance(expiration, IncrexUnixSeconds):  #270 (line in Coconut source)
            _coconut_case_seconds_1 = expiration.x  #270 (line in Coconut source)
            return ["EXAT", _coconut_case_seconds_1]  #270 (line in Coconut source)
        if _coconut.isinstance(expiration, IncrexUnixMilliseconds):  #271 (line in Coconut source)
            _coconut_case_milliseconds_1 = expiration.x  #271 (line in Coconut source)
            return ["PXAT", _coconut_case_milliseconds_1]  #271 (line in Coconut source)
        if _coconut.isinstance(expiration, IncrexPersist):  #272 (line in Coconut source)
            return ["PERSIST",]  #272 (line in Coconut source)


        raise _coconut.NotImplementedError  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    @_coconut_match_params('1 expiration', {"expiration": 'IncrexExpiration', "return": 'T.List[T.Any]'})  #266 (line in Coconut source)
    def increxExpirationToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        if not _coconut_match_check_4:  #268 (line in Coconut source)
            if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, IncrexSeconds):  #268 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is IncrexSeconds and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, IncrexSeconds, 'IncrexSeconds', 1)  #268 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_21[0]  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_4 = True  #268 (line in Coconut source)
            if _coconut_match_check_4:  #268 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #268 (line in Coconut source)

                return ["EX", seconds]  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, IncrexMilliseconds):  #269 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is IncrexMilliseconds and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, IncrexMilliseconds, 'IncrexMilliseconds', 1)  #269 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_milliseconds = _coconut_match_temp_23[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)
                milliseconds = _coconut_match_set_name_milliseconds  #269 (line in Coconut source)

                return ["PX", milliseconds]  #269 (line in Coconut source)

        if not _coconut_match_check_4:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, IncrexUnixSeconds):  #270 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is IncrexUnixSeconds and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, IncrexUnixSeconds, 'IncrexUnixSeconds', 1)  #270 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_25[0]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_4 = True  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #270 (line in Coconut source)

                return ["EXAT", seconds]  #270 (line in Coconut source)

        if not _coconut_match_check_4:  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, IncrexUnixMilliseconds):  #271 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is IncrexUnixMilliseconds and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, IncrexUnixMilliseconds, 'IncrexUnixMilliseconds', 1)  #271 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_milliseconds = _coconut_match_temp_27[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_4 = True  #271 (line in Coconut source)
            if _coconut_match_check_4:  #271 (line in Coconut source)
                milliseconds = _coconut_match_set_name_milliseconds  #271 (line in Coconut source)

                return ["PXAT", milliseconds]  #271 (line in Coconut source)

        if not _coconut_match_check_4:  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, IncrexPersist):  #272 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is IncrexPersist and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, IncrexPersist, 'IncrexPersist', 0)  #272 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_4 = True  #272 (line in Coconut source)
            if _coconut_match_check_4:  #272 (line in Coconut source)

                return ["PERSIST",]  #272 (line in Coconut source)



        if _coconut_match_check_4 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def increxExpirationToArgs', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




@_coconut_tco  #275 (line in Coconut source)
def increxOpts(key: ByteString, opts: IncrexOpts[int]) -> Returning[(_coconut.typing.Tuple[int, int])]:  #275 (line in Coconut source)
    """
    increxOpts :: RedisCtx m f => ByteString -> IncrexOpts Integer -> m (f (Integer, Integer))
    -- increments the numeric value of a key by one and optionally updates its
    --  expiration
    """  #280 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int])  #281 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_0], ["INCREX", key, *_increxCommonArgs(opts)])  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(increxOpts)  #275 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def increxBy(  #284 (line in Coconut source)
    key: ByteString,  #285 (line in Coconut source)
    increment: int,  #286 (line in Coconut source)
    opts: IncrexOpts[int]  #287 (line in Coconut source)
    ) -> Returning[(_coconut.typing.Tuple[int, int])]:  #288 (line in Coconut source)
    """
    increxBy :: RedisCtx m f => ByteString -> Integer -> IncrexOpts Integer -> m (f (Integer, Integer))
    -- increments the integer value of a key by a specific amount and optionally
    --  updates its expiration
    """  #293 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (  #294 (line in Coconut source)
        _coconut.typing.Tuple[int, int])  #295 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_1]  #294 (line in Coconut source)
        , ["INCREX", key, "BYINT", increment, *_increxCommonArgs(opts)])  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(increxBy)  #284 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def increxByFloat(  #299 (line in Coconut source)
    key: ByteString,  #300 (line in Coconut source)
    increment: float,  #301 (line in Coconut source)
    opts: IncrexOpts[float]  #302 (line in Coconut source)
    ) -> Returning[(_coconut.typing.Tuple[float, float])]:  #303 (line in Coconut source)
    """
    increxByFloat :: RedisCtx m f => ByteString -> Double -> IncrexOpts Double -> m (f (Double, Double))
    -- increments the floating-point value of a key by a specific amount and
    --  optionally updates its expiration
    """  #308 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and (  #309 (line in Coconut source)
        _coconut.typing.Tuple[float, float])  #310 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['(_coconut.tuple[float, float])', _coconut_type_expr_2],  #309 (line in Coconut source)
        ["INCREX", key, "BYFLOAT", increment, *_increxCommonArgs(opts)])  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(increxByFloat)  #299 (line in Coconut source)


class GetExOpts(_coconut.NamedTuple("GetExOpts", [("getExSeconds", 'Maybe[int]'), ("getExMilliseconds", 'Maybe[int]'), ("getExUnixSeconds", 'Maybe[int]'), ("getExUnixMilliseconds", 'Maybe[int]'), ("getExPersist", 'bool')])):  #315 (line in Coconut source)
    """
    data GetExOpts = GetExOpts {..}
    """  #324 (line in Coconut source)


    #: defaultGetExOpts :: GetExOpts
    __slots__ = ()  #315 (line in Coconut source)
    _coconut_is_data = True  #315 (line in Coconut source)
    __match_args__ = ('getExSeconds', 'getExMilliseconds', 'getExUnixSeconds', 'getExUnixMilliseconds', 'getExPersist')  #315 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #315 (line in Coconut source)
    def __eq__(self, other):  #315 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #315 (line in Coconut source)
    def __hash__(self):  #315 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #315 (line in Coconut source)
    if not TYPE_CHECKING:  #315 (line in Coconut source)
        getExSeconds: Maybe[int]  #315 (line in Coconut source)
        getExMilliseconds: Maybe[int]  #315 (line in Coconut source)
        getExUnixSeconds: Maybe[int]  #315 (line in Coconut source)
        getExUnixMilliseconds: Maybe[int]  #315 (line in Coconut source)
        getExPersist: bool  #315 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #315 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #315 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #315 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #315 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #315 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getExSeconds, getExMilliseconds, getExUnixSeconds, getExUnixMilliseconds, getExPersist,) = _coconut.data_field_getters(5)  #315 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #315 (line in Coconut source)
    def __new__(cls,  #315 (line in Coconut source)
        getExSeconds: Maybe[int]=nothing,  #316 (line in Coconut source)
        getExMilliseconds: Maybe[int]=nothing,  #317 (line in Coconut source)
        getExUnixSeconds: Maybe[int]=nothing,  #318 (line in Coconut source)
        getExUnixMilliseconds: Maybe[int]=nothing,  #319 (line in Coconut source)
        getExPersist: bool=False):  #320 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getExSeconds, getExMilliseconds, getExUnixSeconds, getExUnixMilliseconds, getExPersist))  #315 (line in Coconut source)
    if not TYPE_CHECKING:  #315 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #315 (line in Coconut source)
        _field_defaults = {"getExSeconds": __new__.__defaults__[0], "getExMilliseconds": __new__.__defaults__[1], "getExUnixSeconds": __new__.__defaults__[2], "getExUnixMilliseconds": __new__.__defaults__[3], "getExPersist": __new__.__defaults__[4]}  #315 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getExSeconds', 'getExMilliseconds', 'getExUnixSeconds', 'getExUnixMilliseconds', 'getExPersist'))  #315 (line in Coconut source)

defaultGetExOpts: GetExOpts = GetExOpts()  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def getexOpts(key: ByteString, opts: GetExOpts) -> Returning[Maybe[bytes]]:  #331 (line in Coconut source)
    """
    getexOpts :: RedisCtx m f => ByteString -> GetExOpts -> m (f (Maybe ByteString))
    -- returns the string value of a key after setting its expiration time
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #336 (line in Coconut source)
        Maybe[bytes], [  #337 (line in Coconut source)
            "GETEX",  #339 (line in Coconut source)
            key,  #340 (line in Coconut source)
            *option(opts.getExSeconds, "EX"),  #341 (line in Coconut source)
            *option(opts.getExMilliseconds, "PX"),  #342 (line in Coconut source)
            *option(opts.getExUnixSeconds, "EXAT"),  #343 (line in Coconut source)
            *option(opts.getExUnixMilliseconds, "PXAT"),  #344 (line in Coconut source)
            *flag(opts.getExPersist, "PERSIST")])  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getexOpts)  #331 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def getrange(key: ByteString, start: int, end: int) -> Returning[bytes]:  #350 (line in Coconut source)
    """
    getrange :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f ByteString)
    -- get a substring of the string stored at a key
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["GETRANGE", key, start, end])  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getrange)  #350 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def getset(key: ByteString, value: ByteString) -> Returning[Maybe[bytes]]:  #358 (line in Coconut source)
    """
    getset :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe ByteString))
    -- set the string value of a key and return its old value
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["GETSET", key, value])  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getset)  #358 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def incr(key: ByteString) -> Returning[int]:  #366 (line in Coconut source)
    """
    incr :: RedisCtx m f => ByteString -> m (f Integer)
    -- increment the integer value of a key by one
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["INCR", key])  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incr)  #366 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def incrby(key: ByteString, increment: int) -> Returning[int]:  #374 (line in Coconut source)
    """
    incrby :: RedisCtx m f => ByteString -> Integer -> m (f Integer)
    -- increment the integer value of a key by the given amount
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["INCRBY", key, increment])  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incrby)  #374 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def incrbyfloat(key: ByteString, increment: float) -> Returning[float]:  #382 (line in Coconut source)
    """
    incrbyfloat :: RedisCtx m f => ByteString -> Double -> m (f Double)
    -- increment the float value of a key by the given amount
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(float, ["INCRBYFLOAT", key, increment])  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incrbyfloat)  #382 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def mget(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #390 (line in Coconut source)
    """
    mget :: RedisCtx m f => NonEmpty ByteString -> m (f [Maybe ByteString])
    -- get the values of all the given keys
    """  #394 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #395 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_3], ["MGET", *keys])  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mget)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def mset(keyValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]) -> Returning[Status]:  #398 (line in Coconut source)
    """
    mset :: RedisCtx m f => NonEmpty (ByteString, ByteString) -> m (f Status)
    -- set multiple keys to multiple values
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["MSET", *flatten(keyValues)])  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mset)  #398 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def msetex(keyValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]) -> Returning[bool]:  #406 (line in Coconut source)
    """
    msetex :: RedisCtx m f => NonEmpty (ByteString, ByteString) -> m (f Bool)
    -- atomically sets multiple string keys with an optional shared expiration in a
    --  single operation
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(msetexOpts)(keyValues, defaultSetOpts)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msetex)  #406 (line in Coconut source)


def _internalSetOptsToArgs(opts: SetOpts) -> T.List[T.Any]:  #415 (line in Coconut source)
    return [  #416 (line in Coconut source)
        *option(opts.setSeconds, "EX"),  #417 (line in Coconut source)
        *option(opts.setMilliseconds, "PX"),  #418 (line in Coconut source)
        *option(opts.setUnixSeconds, "EXAT"),  #419 (line in Coconut source)
        *option(opts.setUnixMilliseconds, "PXAT"),  #420 (line in Coconut source)
        *flag(opts.setKeepTTL, "KEEPTTL"),  #421 (line in Coconut source)
        *option(opts.setCondition)]  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_internalSetOptsToArgs)  #415 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def msetexOpts(keyValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])], opts: SetOpts) -> Returning[bool]:  #426 (line in Coconut source)
    """
    msetexOpts :: RedisCtx m f => NonEmpty (ByteString, ByteString) -> SetOpts -> m (f Bool)
    -- atomically sets multiple string keys with an optional shared expiration in a
    --  single operation
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #432 (line in Coconut source)
        bool,  #433 (line in Coconut source)
        ["MSETEX", len(keyValues), *flatten(keyValues), *_internalSetOptsToArgs(opts)])  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msetexOpts)  #426 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def msetnx(keyValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]) -> Returning[bool]:  #438 (line in Coconut source)
    """
    msetnx :: RedisCtx m f => NonEmpty (ByteString, ByteString) -> m (f Bool)
    -- set multiple keys to multiple values, only if none of the keys exist
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["MSETNX", *flatten(keyValues)])  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msetnx)  #438 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def psetex(key: ByteString, milliseconds: int, value: ByteString) -> Returning[Status]:  #446 (line in Coconut source)
    """
    psetex :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Status)
    -- set the value and expiration in milliseconds of a key
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["PSETEX", key, milliseconds, value])  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(psetex)  #446 (line in Coconut source)


class _coconut_union_Condition(_coconut.union_base):  #454 (line in Coconut source)
    """
    data Condition = Nx | Xx
    """  #457 (line in Coconut source)
    __slots__ = ()  #454 (line in Coconut source)
    if TYPE_CHECKING:  #454 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Nx], _coconut.typing.Type[Xx]], ...]]'  #454 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Condition]]'  #454 (line in Coconut source)
    else:  #454 (line in Coconut source)
        _coconut_union_variants = ('Nx', 'Xx')  #454 (line in Coconut source)

    if TYPE_CHECKING:  #462 (line in Coconut source)
        def __encode__(self: Condition) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #462 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #462 (line in Coconut source)
                if _coconut.isinstance(self, Nx) or _coconut.isinstance(self, Xx):  #462 (line in Coconut source)
                    pass  #462 (line in Coconut source)
                else:  #462 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #462 (line in Coconut source)
            if _coconut.isinstance(self, Nx):  #464 (line in Coconut source)
                return b"NX"  #464 (line in Coconut source)
            if _coconut.isinstance(self, Xx):  #465 (line in Coconut source)
                return b"XX"  #465 (line in Coconut source)


            raise _coconut.NotImplementedError  #462 (line in Coconut source)
    else:  #462 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #462 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #462 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #462 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #462 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #462 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #462 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #462 (line in Coconut source)
            if not _coconut_match_check_5:  #464 (line in Coconut source)
                if _coconut_match_args_len == 1:  #464 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #464 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Nx):  #464 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Nx and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, Nx, 'Nx', 0)  #464 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #464 (line in Coconut source)
                            if not _coconut_match_kwargs:  #464 (line in Coconut source)
                                _coconut_match_check_5 = True  #464 (line in Coconut source)
                if _coconut_match_check_5:  #464 (line in Coconut source)

                    return b"NX"  #464 (line in Coconut source)

            if not _coconut_match_check_5:  #465 (line in Coconut source)
                if _coconut_match_args_len == 1:  #465 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #465 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Xx):  #465 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Xx and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, Xx, 'Xx', 0)  #465 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #465 (line in Coconut source)
                            if not _coconut_match_kwargs:  #465 (line in Coconut source)
                                _coconut_match_check_5 = True  #465 (line in Coconut source)
                if _coconut_match_check_5:  #465 (line in Coconut source)

                    return b"XX"  #465 (line in Coconut source)



            if _coconut_match_check_5 is False:  #462 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #462 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #454 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Condition = _coconut.class_named(_coconut_py_str('Condition'))(_coconut_union_Condition)  #454 (line in Coconut source)
class Nx(_coconut_union_Condition, _coconut.collections.namedtuple("Nx", ()), _coconut.union_variant):  #458 (line in Coconut source)
    __slots__ = ()  #458 (line in Coconut source)
    _coconut_is_data = True  #458 (line in Coconut source)
    __match_args__ = ()  #458 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #458 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #458 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #458 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #458 (line in Coconut source)
    def __eq__(self, other):  #458 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #458 (line in Coconut source)
    def __hash__(self):  #458 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #458 (line in Coconut source)
    if not TYPE_CHECKING:  #458 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #458 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #458 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #458 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #458 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #458 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #458 (line in Coconut source)

class Xx(_coconut_union_Condition, _coconut.collections.namedtuple("Xx", ()), _coconut.union_variant):  #459 (line in Coconut source)
    __slots__ = ()  #459 (line in Coconut source)
    _coconut_is_data = True  #459 (line in Coconut source)
    __match_args__ = ()  #459 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #459 (line in Coconut source)
    def __eq__(self, other):  #459 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #459 (line in Coconut source)
    def __hash__(self):  #459 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #459 (line in Coconut source)
    if not TYPE_CHECKING:  #459 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #459 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #459 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #459 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #459 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #459 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #459 (line in Coconut source)


if TYPE_CHECKING:  #454 (line in Coconut source)
    Condition: _coconut.typing.TypeAlias = Nx | Xx  #454 (line in Coconut source)
else:  #454 (line in Coconut source)
    _coconut_union_Condition.__union_variants__ = (Nx, Xx)  #454 (line in Coconut source)
    _coconut_union_Condition.__union__ = _coconut_union_Condition  #454 (line in Coconut source)
    Condition = _coconut_union_Condition  #454 (line in Coconut source)

class SetOpts(_coconut.NamedTuple("SetOpts", [("setSeconds", 'Maybe[int]'), ("setMilliseconds", 'Maybe[int]'), ("setUnixSeconds", 'Maybe[int]'), ("setUnixMilliseconds", 'Maybe[int]'), ("setCondition", 'Maybe[Condition]'), ("setKeepTTL", 'bool')])):  #468 (line in Coconut source)
    """
    data SetOpts = SetOpts {..}
    """  #478 (line in Coconut source)


    #: defaultSetOpts :: SetOpts
    __slots__ = ()  #468 (line in Coconut source)
    _coconut_is_data = True  #468 (line in Coconut source)
    __match_args__ = ('setSeconds', 'setMilliseconds', 'setUnixSeconds', 'setUnixMilliseconds', 'setCondition', 'setKeepTTL')  #468 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #468 (line in Coconut source)
    def __eq__(self, other):  #468 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #468 (line in Coconut source)
    def __hash__(self):  #468 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #468 (line in Coconut source)
    if not TYPE_CHECKING:  #468 (line in Coconut source)
        setSeconds: Maybe[int]  #468 (line in Coconut source)
        setMilliseconds: Maybe[int]  #468 (line in Coconut source)
        setUnixSeconds: Maybe[int]  #468 (line in Coconut source)
        setUnixMilliseconds: Maybe[int]  #468 (line in Coconut source)
        setCondition: Maybe[Condition]  #468 (line in Coconut source)
        setKeepTTL: bool  #468 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #468 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #468 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #468 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #468 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #468 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (setSeconds, setMilliseconds, setUnixSeconds, setUnixMilliseconds, setCondition, setKeepTTL,) = _coconut.data_field_getters(6)  #468 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #468 (line in Coconut source)
    def __new__(cls,  #468 (line in Coconut source)
        setSeconds: Maybe[int]=nothing,  #469 (line in Coconut source)
        setMilliseconds: Maybe[int]=nothing,  #470 (line in Coconut source)
        setUnixSeconds: Maybe[int]=nothing,  #471 (line in Coconut source)
        setUnixMilliseconds: Maybe[int]=nothing,  #472 (line in Coconut source)
        setCondition: Maybe[Condition]=nothing,  #473 (line in Coconut source)
        setKeepTTL: bool=False):  #474 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (setSeconds, setMilliseconds, setUnixSeconds, setUnixMilliseconds, setCondition, setKeepTTL))  #468 (line in Coconut source)
    if not TYPE_CHECKING:  #468 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #468 (line in Coconut source)
        _field_defaults = {"setSeconds": __new__.__defaults__[0], "setMilliseconds": __new__.__defaults__[1], "setUnixSeconds": __new__.__defaults__[2], "setUnixMilliseconds": __new__.__defaults__[3], "setCondition": __new__.__defaults__[4], "setKeepTTL": __new__.__defaults__[5]}  #468 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('setSeconds', 'setMilliseconds', 'setUnixSeconds', 'setUnixMilliseconds', 'setCondition', 'setKeepTTL'))  #468 (line in Coconut source)

defaultSetOpts: SetOpts = SetOpts()  #482 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #482 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def set(key: ByteString, value: ByteString) -> Returning[Status]:  #485 (line in Coconut source)
    """
    set :: RedisCtx m f => ByteString -> ByteString -> m (f Status)
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["SET", key, value])  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #485 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def setOpts(key: ByteString, value: ByteString, opts: SetOpts) -> Returning[Status]:  #492 (line in Coconut source)
    """
    setOpts :: RedisCtx m f => ByteString -> ByteString -> SetOpts -> m (f Status)
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["SET", key, value, *_internalSetOptsToArgs(opts)])  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOpts)  #492 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def setGet(key: ByteString, value: ByteString) -> Returning[bytes]:  #499 (line in Coconut source)
    """
    setGet :: RedisCtx m f => ByteString -> ByteString -> m (f ByteString)
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["SET", key, value, "GET"])  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGet)  #499 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def setGetOpts(key: ByteString, value: ByteString, opts: SetOpts) -> Returning[bytes]:  #506 (line in Coconut source)
    """
    setGetOpts :: RedisCtx m f => ByteString -> ByteString -> SetOpts -> m (f ByteString)
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["SET", key, value, "GET", *_internalSetOptsToArgs(opts)])  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGetOpts)  #506 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def setbit(key: ByteString, offset: int, value: ByteString) -> Returning[int]:  #513 (line in Coconut source)
    """
    setbit :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Integer)
    -- sets or clears the bit at offset in the string value stored at key
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["SETBIT", key, offset, value])  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setbit)  #513 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def setex(key: ByteString, seconds: int, value: ByteString) -> Returning[Status]:  #521 (line in Coconut source)
    """
    setex :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Status)
    -- set the value and expiration of a key
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["SETEX", key, seconds, value])  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setex)  #521 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def setnx(key: ByteString, value: ByteString) -> Returning[bool]:  #529 (line in Coconut source)
    """
    setnx :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- sets the value of a key, only if the key does not exist
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["SETNX", key, value])  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setnx)  #529 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def setrange(key: ByteString, offset: int, value: ByteString) -> Returning[int]:  #537 (line in Coconut source)
    """
    setrange :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Integer)
    -- overwrite part of a string at key starting at the specified offset
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["SETRANGE", key, offset, value])  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setrange)  #537 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def strlen(key: ByteString) -> Returning[int]:  #545 (line in Coconut source)
    """
    strlen :: RedisCtx m f => ByteString -> m (f Integer)
    -- get the length of the value stored in a key
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["STRLEN", key])  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strlen)  #545 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def substr(key: ByteString, start: int, end: int) -> Returning[bytes]:  #553 (line in Coconut source)
    """
    substr :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f ByteString)
    -- get a substring of the string stored at a key
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["SUBSTR", key, start, end])  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substr)  #553 (line in Coconut source)


__all__ = [  #561 (line in Coconut source)
    "SizeCondition",  #562 (line in Coconut source)
    "CGT",  #563 (line in Coconut source)
    "CLT",  #564 (line in Coconut source)
    "append",  #565 (line in Coconut source)
    "bitcount",  #566 (line in Coconut source)
    "bitcountRange",  #567 (line in Coconut source)
    "bitopAnd",  #568 (line in Coconut source)
    "bitopOr",  #569 (line in Coconut source)
    "bitopXor",  #570 (line in Coconut source)
    "bitopNot",  #571 (line in Coconut source)
    "bitpos",  #572 (line in Coconut source)
    "bitposOpts",  #573 (line in Coconut source)
    "BitposOpts",  #574 (line in Coconut source)
    "BitposOptsStart",  #575 (line in Coconut source)
    "BitposOptsStartEnd",  #576 (line in Coconut source)
    "BitposType",  #577 (line in Coconut source)
    "Byte",  #578 (line in Coconut source)
    "Bit",  #579 (line in Coconut source)
    "decr",  #580 (line in Coconut source)
    "decrby",  #581 (line in Coconut source)
    "delex",  #582 (line in Coconut source)
    "DelexCondition",  #583 (line in Coconut source)
    "DelexIfEq",  #584 (line in Coconut source)
    "DelexIfNe",  #585 (line in Coconut source)
    "DelexIfDigestEq",  #586 (line in Coconut source)
    "DelexIfDigestNe",  #587 (line in Coconut source)
    "delexWhen",  #588 (line in Coconut source)
    "digest",  #589 (line in Coconut source)
    "get",  #590 (line in Coconut source)
    "getbit",  #591 (line in Coconut source)
    "getdel",  #592 (line in Coconut source)
    "getex",  #593 (line in Coconut source)
    "IncrexExpiration",  #594 (line in Coconut source)
    "IncrexSeconds",  #595 (line in Coconut source)
    "IncrexMilliseconds",  #596 (line in Coconut source)
    "IncrexUnixSeconds",  #597 (line in Coconut source)
    "IncrexUnixMilliseconds",  #598 (line in Coconut source)
    "IncrexPersist",  #599 (line in Coconut source)
    "IncrexOpts",  #600 (line in Coconut source)
    "defaultIncrexOpts",  #601 (line in Coconut source)
    "increx",  #602 (line in Coconut source)
    "increxOpts",  #603 (line in Coconut source)
    "increxBy",  #604 (line in Coconut source)
    "increxByFloat",  #605 (line in Coconut source)
    "GetExOpts",  #606 (line in Coconut source)
    "defaultGetExOpts",  #607 (line in Coconut source)
    "getexOpts",  #608 (line in Coconut source)
    "getrange",  #609 (line in Coconut source)
    "getset",  #610 (line in Coconut source)
    "incr",  #611 (line in Coconut source)
    "incrby",  #612 (line in Coconut source)
    "incrbyfloat",  #613 (line in Coconut source)
    "mget",  #614 (line in Coconut source)
    "mset",  #615 (line in Coconut source)
    "msetex",  #616 (line in Coconut source)
    "msetexOpts",  #617 (line in Coconut source)
    "msetnx",  #618 (line in Coconut source)
    "psetex",  #619 (line in Coconut source)
    "Condition",  #620 (line in Coconut source)
    "Nx",  #621 (line in Coconut source)
    "Xx",  #622 (line in Coconut source)
    "SetOpts",  #623 (line in Coconut source)
    "defaultSetOpts",  #624 (line in Coconut source)
    "set",  #625 (line in Coconut source)
    "setOpts",  #626 (line in Coconut source)
    "setGet",  #627 (line in Coconut source)
    "setGetOpts",  #628 (line in Coconut source)
    "setbit",  #629 (line in Coconut source)
    "setex",  #630 (line in Coconut source)
    "setnx",  #631 (line in Coconut source)
    "setrange",  #632 (line in Coconut source)
    "strlen",  #633 (line in Coconut source)
    "substr"]  #634 (line in Coconut source)
