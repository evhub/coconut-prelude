#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb63230a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Lists.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Lists: lists, which things can be put on and taken from
at both ends.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #9 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #9 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #10 (line in Coconut source)
from prelude.Database.Redis.Types import option  #10 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #10 (line in Coconut source)


@_coconut_tco  #13 (line in Coconut source)
def blpop(keys_: _coconut.typing.Sequence[ByteString], timeout: int) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, bytes])]]:  #13 (line in Coconut source)
    """
    blpop :: RedisCtx m f => [ByteString] -> Integer -> m (f (Maybe (ByteString, ByteString)))
    -- remove and get the first element in a list, or block until one is available
    """  #17 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, bytes])]  #18 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, bytes])]', _coconut_type_expr_0], ["BLPOP", *keys_, timeout])  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blpop)  #13 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def blpopFloat(keys_: _coconut.typing.Sequence[ByteString], timeout: float) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, bytes])]]:  #21 (line in Coconut source)
    """
    blpopFloat :: RedisCtx m f => [ByteString] -> Double -> m (f (Maybe (ByteString, ByteString)))
    -- remove and get the first element in a list, or block until one is
    --  available, for a number of seconds that doesn't have to be whole
    """  #26 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, bytes])]  #27 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, bytes])]', _coconut_type_expr_1], ["BLPOP", *keys_, timeout])  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blpopFloat)  #21 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def blmpop(  #30 (line in Coconut source)
    timeout: float,  #31 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #32 (line in Coconut source)
    direction: ListDirection  #33 (line in Coconut source)
    ) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[bytes]])]]:  #34 (line in Coconut source)
    """
    blmpop :: RedisCtx m f => Double -> NonEmpty ByteString -> ListDirection -> m (f (Maybe
        (ByteString, [ByteString])))
    -- pops one or more elements from the first non-empty list from a list of keys,
    --  or blocks until one is available
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(blmpopCount)(timeout, keys, direction, 1)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blmpop)  #30 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def blmpopCount(  #44 (line in Coconut source)
    timeout: float,  #45 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #46 (line in Coconut source)
    direction: ListDirection,  #47 (line in Coconut source)
    count: int  #48 (line in Coconut source)
    ) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[bytes]])]]:  #49 (line in Coconut source)
    """
    blmpopCount :: RedisCtx m f => Double -> NonEmpty ByteString -> ListDirection -> Integer -> m
        (f (Maybe (ByteString, [ByteString])))
    -- pops one or more elements from the first non-empty list from a list of keys,
    --  or blocks until one is available
    """  #55 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[bytes]])]  #56 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, _coconut.typing.Sequence[bytes]])]', _coconut_type_expr_2],  #56 (line in Coconut source)
        ["BLMPOP", timeout, len(keys), *keys, direction, "COUNT", count])  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blmpopCount)  #44 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def blmove(  #62 (line in Coconut source)
    source: ByteString,  #63 (line in Coconut source)
    destination: ByteString,  #64 (line in Coconut source)
    from_: ListDirection,  #65 (line in Coconut source)
    to: ListDirection,  #66 (line in Coconut source)
    timeout: int  #67 (line in Coconut source)
    ) -> Returning[Maybe[bytes]]:  #68 (line in Coconut source)
    """
    blmove :: RedisCtx m f => ByteString -> ByteString -> ListDirection -> ListDirection -> Integer
        -> m (f (Maybe ByteString))
    -- move an element after taking it from one list and pushing it to another, or
    --  blocks until one is available
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["BLMOVE", source, destination, from_, to, timeout])  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blmove)  #62 (line in Coconut source)


class _coconut_union_ListDirection(_coconut.union_base):  #78 (line in Coconut source)
    """
    data ListDirection = ListLeft | ListRight
    """  #81 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ListLeft], _coconut.typing.Type[ListRight]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ListDirection]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('ListLeft', 'ListRight')  #78 (line in Coconut source)

    if TYPE_CHECKING:  #86 (line in Coconut source)
        def __encode__(self: ListDirection) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #86 (line in Coconut source)
                if _coconut.isinstance(self, ListLeft) or _coconut.isinstance(self, ListRight):  #86 (line in Coconut source)
                    pass  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #86 (line in Coconut source)
            if _coconut.isinstance(self, ListLeft):  #88 (line in Coconut source)
                return b"LEFT"  #88 (line in Coconut source)
            if _coconut.isinstance(self, ListRight):  #89 (line in Coconut source)
                return b"RIGHT"  #89 (line in Coconut source)


            raise _coconut.NotImplementedError  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #86 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
            if not _coconut_match_check_0:  #88 (line in Coconut source)
                if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ListLeft):  #88 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ListLeft and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, ListLeft, 'ListLeft', 0)  #88 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)

                    return b"LEFT"  #88 (line in Coconut source)

            if not _coconut_match_check_0:  #89 (line in Coconut source)
                if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ListRight):  #89 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ListRight and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, ListRight, 'ListRight', 0)  #89 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #89 (line in Coconut source)
                            if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)

                    return b"RIGHT"  #89 (line in Coconut source)



            if _coconut_match_check_0 is False:  #86 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ListDirection = _coconut.class_named(_coconut_py_str('ListDirection'))(_coconut_union_ListDirection)  #78 (line in Coconut source)
class ListLeft(_coconut_union_ListDirection, _coconut.collections.namedtuple("ListLeft", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

class ListRight(_coconut_union_ListDirection, _coconut.collections.namedtuple("ListRight", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    ListDirection = ListLeft | ListRight  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_ListDirection.__union_variants__ = (ListLeft, ListRight)  #78 (line in Coconut source)
    _coconut_union_ListDirection.__union__ = _coconut_union_ListDirection  #78 (line in Coconut source)
    ListDirection = _coconut_union_ListDirection  #78 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def brpop(keys: _coconut.typing.Sequence[ByteString], timeout: int) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, bytes])]]:  #92 (line in Coconut source)
    """
    brpop :: RedisCtx m f => NonEmpty ByteString -> Integer -> m (f (Maybe (ByteString, ByteString)))
    -- remove and get the last element in a list, or block until one is available
    """  #96 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, bytes])]  #97 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, bytes])]', _coconut_type_expr_3], ["BRPOP", *keys, timeout])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brpop)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def brpopFloat(key: _coconut.typing.Sequence[ByteString], timeout: float) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, bytes])]]:  #100 (line in Coconut source)
    """
    brpopFloat :: RedisCtx m f => [ByteString] -> Double -> m (f (Maybe (ByteString, ByteString)))
    -- remove and get the last element in a list, or block until one is available
    """  #104 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, bytes])]  #105 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, bytes])]', _coconut_type_expr_4], ["BRPOP", *key, timeout])  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brpopFloat)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def brpoplpush(  #108 (line in Coconut source)
    source: ByteString,  #109 (line in Coconut source)
    destination: ByteString,  #110 (line in Coconut source)
    timeout: int  #111 (line in Coconut source)
    ) -> Returning[Maybe[bytes]]:  #112 (line in Coconut source)
    """
    brpoplpush :: RedisCtx m f => ByteString -> ByteString -> Integer -> m (f (Maybe ByteString))
    -- pop a value from a list, push it to another list and return it
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["BRPOPLPUSH", source, destination, timeout])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brpoplpush)  #108 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def lindex(key: ByteString, index: int) -> Returning[Maybe[bytes]]:  #120 (line in Coconut source)
    """
    lindex :: RedisCtx m f => ByteString -> Integer -> m (f (Maybe ByteString))
    -- get an element from a list by its index
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["LINDEX", key, index])  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lindex)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def linsertBefore(  #128 (line in Coconut source)
    key: ByteString,  #129 (line in Coconut source)
    pivot: ByteString,  #130 (line in Coconut source)
    value: ByteString  #131 (line in Coconut source)
    ) -> Returning[int]:  #132 (line in Coconut source)
    """
    linsertBefore :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Integer)
    -- insert an element before or after another element in a list
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["LINSERT", key, "BEFORE", pivot, value])  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linsertBefore)  #128 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def linsertAfter(  #140 (line in Coconut source)
    key: ByteString,  #141 (line in Coconut source)
    pivot: ByteString,  #142 (line in Coconut source)
    value: ByteString  #143 (line in Coconut source)
    ) -> Returning[int]:  #144 (line in Coconut source)
    """
    linsertAfter :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Integer)
    -- insert an element before or after another element in a list
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["LINSERT", key, "AFTER", pivot, value])  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linsertAfter)  #140 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def llen(key: ByteString) -> Returning[int]:  #152 (line in Coconut source)
    """
    llen :: RedisCtx m f => ByteString -> m (f Integer)
    -- get the length of a list
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["LLEN", key])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(llen)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def lmpop(  #160 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #161 (line in Coconut source)
    direction: ListDirection  #162 (line in Coconut source)
    ) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[bytes]])]]:  #163 (line in Coconut source)
    """
    lmpop :: RedisCtx m f => NonEmpty ByteString -> ListDirection -> m (f (Maybe (ByteString, [ByteString])))
    -- pops one or more elements from the first non-empty list from a list of keys
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(lmpopCount)(keys, direction, 1)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmpop)  #160 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def lmpopCount(  #171 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #172 (line in Coconut source)
    direction: ListDirection,  #173 (line in Coconut source)
    count: int  #174 (line in Coconut source)
    ) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[bytes]])]]:  #175 (line in Coconut source)
    """
    lmpopCount :: RedisCtx m f => NonEmpty ByteString -> ListDirection -> Integer -> m (f (Maybe
        (ByteString, [ByteString])))
    -- pops one or more elements from the first non-empty list from a list of keys
    """  #180 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[bytes]])]  #181 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, _coconut.typing.Sequence[bytes]])]', _coconut_type_expr_5],  #181 (line in Coconut source)
        ["LMPOP", len(keys), *keys, direction, "COUNT", count])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmpopCount)  #171 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def lpos(key: ByteString, element: ByteString) -> Returning[Maybe[int]]:  #187 (line in Coconut source)
    """
    lpos :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe Integer))
    -- returns the index of the first matching element in a list
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(lposOpts)(key, element, defaultLPosOpts)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpos)  #187 (line in Coconut source)


class LPosOpts(_coconut.NamedTuple("LPosOpts", [("lposRank", 'Maybe[int]'), ("lposMaxlen", 'Maybe[int]')])):  #195 (line in Coconut source)
    """
    data LPosOpts = LPosOpts {..}
    """  #198 (line in Coconut source)


    #: defaultLPosOpts :: LPosOpts
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('lposRank', 'lposMaxlen')  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        lposRank: Maybe[int]  #195 (line in Coconut source)
        lposMaxlen: Maybe[int]  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lposRank, lposMaxlen,) = _coconut.data_field_getters(2)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)
    def __new__(cls, lposRank: Maybe[int]=nothing, lposMaxlen: Maybe[int]=nothing):  #195 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (lposRank, lposMaxlen))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #195 (line in Coconut source)
        _field_defaults = {"lposRank": __new__.__defaults__[0], "lposMaxlen": __new__.__defaults__[1]}  #195 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lposRank', 'lposMaxlen'))  #195 (line in Coconut source)

defaultLPosOpts: LPosOpts = LPosOpts()  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)


def _lposOptsToArgs(opts: LPosOpts) -> T.List[T.Any]:  #205 (line in Coconut source)
    return [*option(opts.lposRank, "RANK"), *option(opts.lposMaxlen, "MAXLEN")]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lposOptsToArgs)  #205 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def lposOpts(  #209 (line in Coconut source)
    key: ByteString,  #210 (line in Coconut source)
    element: ByteString,  #211 (line in Coconut source)
    opts: LPosOpts  #212 (line in Coconut source)
    ) -> Returning[Maybe[int]]:  #213 (line in Coconut source)
    """
    lposOpts :: RedisCtx m f => ByteString -> ByteString -> LPosOpts -> m (f (Maybe Integer))
    -- returns the index of the first matching element in a list
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[int], ["LPOS", key, element, *_lposOptsToArgs(opts)])  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lposOpts)  #209 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def lposCount(key: ByteString, element: ByteString, count: int) -> Returning[_coconut.typing.Sequence[int]]:  #221 (line in Coconut source)
    """
    lposCount :: RedisCtx m f => ByteString -> ByteString -> Integer -> m (f [Integer])
    -- returns the indexes of matching elements in a list
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(lposCountOpts)(key, element, count, defaultLPosOpts)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lposCount)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def lposCountOpts(  #229 (line in Coconut source)
    key: ByteString,  #230 (line in Coconut source)
    element: ByteString,  #231 (line in Coconut source)
    count: int,  #232 (line in Coconut source)
    opts: LPosOpts  #233 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[int]]:  #234 (line in Coconut source)
    """
    lposCountOpts :: RedisCtx m f => ByteString -> ByteString -> Integer -> LPosOpts -> m (f [Integer])
    -- returns the indexes of matching elements in a list
    """  #238 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #239 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_6]  #239 (line in Coconut source)
        , ["LPOS", key, element, "COUNT", count, *_lposOptsToArgs(opts)])  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lposCountOpts)  #229 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def lpop(key: ByteString) -> Returning[Maybe[bytes]]:  #244 (line in Coconut source)
    """
    lpop :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- remove and get the first element in a list
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["LPOP", key])  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpop)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def lpopCount(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #252 (line in Coconut source)
    """
    lpopCount :: RedisCtx m f => ByteString -> Integer -> m (f [ByteString])
    -- remove and get the first element in a list
    """  #256 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #257 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_7], ["LPOP", key, count])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpopCount)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def lmove(  #260 (line in Coconut source)
    source: ByteString,  #261 (line in Coconut source)
    destination: ByteString,  #262 (line in Coconut source)
    from_: ListDirection,  #263 (line in Coconut source)
    to: ListDirection  #264 (line in Coconut source)
    ) -> Returning[Maybe[bytes]]:  #265 (line in Coconut source)
    """
    lmove :: RedisCtx m f => ByteString -> ByteString -> ListDirection -> ListDirection -> m (f
        (Maybe ByteString))
    -- move an element after taking it from one list and pushing it to another
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["LMOVE", source, destination, from_, to])  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmove)  #260 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def lpush(key: ByteString, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #274 (line in Coconut source)
    """
    lpush :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- prepend one or multiple values to a list
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["LPUSH", key, *values])  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpush)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def lpushx(key: ByteString, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #282 (line in Coconut source)
    """
    lpushx :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- prepend a value to a list, only if the list exists
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["LPUSHX", key, *values])  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpushx)  #282 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def lrange(key: ByteString, start: int, stop: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #290 (line in Coconut source)
    """
    lrange :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f [ByteString])
    -- get a range of elements from a list
    """  #294 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #295 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_8], ["LRANGE", key, start, stop])  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lrange)  #290 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def lrem(key: ByteString, count: int, value: ByteString) -> Returning[int]:  #298 (line in Coconut source)
    """
    lrem :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Integer)
    -- remove elements from a list
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["LREM", key, count, value])  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lrem)  #298 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def lset(key: ByteString, index: int, value: ByteString) -> Returning[Status]:  #306 (line in Coconut source)
    """
    lset :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Status)
    -- set the value of an element in a list by its index
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["LSET", key, index, value])  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lset)  #306 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def ltrim(key: ByteString, start: int, stop: int) -> Returning[Status]:  #314 (line in Coconut source)
    """
    ltrim :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f Status)
    -- trim a list to the specified range
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["LTRIM", key, start, stop])  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ltrim)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def rpop(key: ByteString) -> Returning[Maybe[bytes]]:  #322 (line in Coconut source)
    """
    rpop :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- remove and get the last element in a list
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["RPOP", key])  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpop)  #322 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def rpopCount(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #330 (line in Coconut source)
    """
    rpopCount :: RedisCtx m f => ByteString -> Integer -> m (f [ByteString])
    -- remove and get the last element in a list
    """  #334 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #335 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_9], ["RPOP", key, count])  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpopCount)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def rpoplpush(source: ByteString, destination: ByteString) -> Returning[Maybe[bytes]]:  #338 (line in Coconut source)
    """
    rpoplpush :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe ByteString))
    -- remove the last element in a list, prepend it to another list and return
    --  that element f it existed
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["RPOPLPUSH", source, destination])  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpoplpush)  #338 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def rpush(key: ByteString, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #347 (line in Coconut source)
    """
    rpush :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- append one or multiple values to a list
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["RPUSH", key, *values])  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpush)  #347 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def rpushx(key: ByteString, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #355 (line in Coconut source)
    """
    rpushx :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- for each element added
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["RPUSHX", key, *values])  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpushx)  #355 (line in Coconut source)


__all__ = [  #363 (line in Coconut source)
    "blpop",  #364 (line in Coconut source)
    "blpopFloat",  #365 (line in Coconut source)
    "blmpop",  #366 (line in Coconut source)
    "blmpopCount",  #367 (line in Coconut source)
    "blmove",  #368 (line in Coconut source)
    "ListDirection",  #369 (line in Coconut source)
    "ListLeft",  #370 (line in Coconut source)
    "ListRight",  #371 (line in Coconut source)
    "brpop",  #372 (line in Coconut source)
    "brpopFloat",  #373 (line in Coconut source)
    "brpoplpush",  #374 (line in Coconut source)
    "lindex",  #375 (line in Coconut source)
    "linsertBefore",  #376 (line in Coconut source)
    "linsertAfter",  #377 (line in Coconut source)
    "llen",  #378 (line in Coconut source)
    "lmpop",  #379 (line in Coconut source)
    "lmpopCount",  #380 (line in Coconut source)
    "lpos",  #381 (line in Coconut source)
    "LPosOpts",  #382 (line in Coconut source)
    "defaultLPosOpts",  #383 (line in Coconut source)
    "lposOpts",  #384 (line in Coconut source)
    "lposCount",  #385 (line in Coconut source)
    "lposCountOpts",  #386 (line in Coconut source)
    "lpop",  #387 (line in Coconut source)
    "lpopCount",  #388 (line in Coconut source)
    "lmove",  #389 (line in Coconut source)
    "lpush",  #390 (line in Coconut source)
    "lpushx",  #391 (line in Coconut source)
    "lrange",  #392 (line in Coconut source)
    "lrem",  #393 (line in Coconut source)
    "lset",  #394 (line in Coconut source)
    "ltrim",  #395 (line in Coconut source)
    "rpop",  #396 (line in Coconut source)
    "rpopCount",  #397 (line in Coconut source)
    "rpoplpush",  #398 (line in Coconut source)
    "rpush",  #399 (line in Coconut source)
    "rpushx"]  #400 (line in Coconut source)
