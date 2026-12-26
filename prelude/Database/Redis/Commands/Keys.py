#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xddaf518a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Keys.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Keys: commands for keys, whatever their values are.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Database.Redis.Commands.Strings import Condition  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Strings import SizeCondition  #9 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #10 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #10 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #11 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #12 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #12 (line in Coconut source)
from prelude.Database.Redis.Types import encode  #12 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #12 (line in Coconut source)
from prelude.Database.Redis.Types import option  #12 (line in Coconut source)
from prelude.Database.Redis.Types import RedisType  #12 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #12 (line in Coconut source)
from prelude.typevars import TypeForm  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def copy(source: ByteString, destination: ByteString) -> Returning[bool]:  #18 (line in Coconut source)
    """
    copy :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- copies the value of a key to a new key
    """  #22 (line in Coconut source)
    return _coconut_tail_call_of(copyOpts)(source, destination, defaultCopyOpts)  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #18 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def copyOpts(  #26 (line in Coconut source)
    source: ByteString,  #27 (line in Coconut source)
    destination: ByteString,  #28 (line in Coconut source)
    opts: CopyOpts  #29 (line in Coconut source)
    ) -> Returning[bool]:  #30 (line in Coconut source)
    """
    copyOpts :: RedisCtx m f => ByteString -> ByteString -> CopyOpts -> m (f Bool)
    -- copies the value of a key to a new key
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #35 (line in Coconut source)
        bool, [  #36 (line in Coconut source)
            "COPY",  #38 (line in Coconut source)
            source,  #39 (line in Coconut source)
            destination,  #40 (line in Coconut source)
            *option(opts.copyDestinationDb, "DB"),  #41 (line in Coconut source)
            *flag(opts.copyReplace, "REPLACE")])  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyOpts)  #26 (line in Coconut source)


class CopyOpts(_coconut.NamedTuple("CopyOpts", [("copyDestinationDb", 'Maybe[int]'), ("copyReplace", 'bool')])):  #47 (line in Coconut source)
    """
    data CopyOpts = CopyOpts {..}
    -- options for the copy command
    """  #51 (line in Coconut source)


    #: defaultCopyOpts :: CopyOpts
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('copyDestinationDb', 'copyReplace')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        copyDestinationDb: Maybe[int]  #47 (line in Coconut source)
        copyReplace: bool  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (copyDestinationDb, copyReplace,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    def __new__(cls, copyDestinationDb: Maybe[int]=nothing, copyReplace: bool=False):  #47 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (copyDestinationDb, copyReplace))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #47 (line in Coconut source)
        _field_defaults = {"copyDestinationDb": __new__.__defaults__[0], "copyReplace": __new__.__defaults__[1]}  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('copyDestinationDb', 'copyReplace'))  #47 (line in Coconut source)

defaultCopyOpts: CopyOpts = CopyOpts()  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def del_(keys: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #58 (line in Coconut source)
    """
    del :: RedisCtx m f => NonEmpty ByteString -> m (f Integer)
    -- delete a key
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["DEL", *keys])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(del_)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def dump(key: ByteString) -> Returning[bytes]:  #66 (line in Coconut source)
    """
    dump :: RedisCtx m f => ByteString -> m (f ByteString)
    -- return a serialized version of the value stored at the specified key
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["DUMP", key])  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dump)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def exists(key: ByteString) -> Returning[bool]:  #74 (line in Coconut source)
    """
    exists :: RedisCtx m f => ByteString -> m (f Bool)
    -- determine if a key exists
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["EXISTS", key])  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def expire(key: ByteString, seconds: int) -> Returning[bool]:  #82 (line in Coconut source)
    """
    expire :: RedisCtx m f => ByteString -> Integer -> m (f Bool)
    -- set a key's time to live in seconds
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["EXPIRE", key, seconds])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expire)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def expireOpts(key: ByteString, seconds: int, opts: ExpireOpts) -> Returning[bool]:  #90 (line in Coconut source)
    """
    expireOpts :: RedisCtx m f => ByteString -> Integer -> ExpireOpts -> m (f Bool)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["EXPIRE", key, seconds, opts])  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expireOpts)  #90 (line in Coconut source)


class _coconut_union_ExpireOpts(_coconut.union_base):  #97 (line in Coconut source)
    """
    data ExpireOpts = ExpireOptsTime Condition | ExpireOptsValue SizeCondition
    """  #100 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ExpireOptsTime], _coconut.typing.Type[ExpireOptsValue]], ...]]'  #97 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExpireOpts]]'  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        _coconut_union_variants = ('ExpireOptsTime', 'ExpireOptsValue')  #97 (line in Coconut source)

    if TYPE_CHECKING:  #105 (line in Coconut source)
        @_coconut_tco  #105 (line in Coconut source)
        def __encode__(self: ExpireOpts) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #105 (line in Coconut source)
                if _coconut.isinstance(self, ExpireOptsTime) or _coconut.isinstance(self, ExpireOptsValue):  #105 (line in Coconut source)
                    pass  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #105 (line in Coconut source)
            if _coconut.isinstance(self, ExpireOptsTime):  #107 (line in Coconut source)
                _coconut_case_x_0 = self.x  #107 (line in Coconut source)
                return encode(_coconut_case_x_0)  #107 (line in Coconut source)
            if _coconut.isinstance(self, ExpireOptsValue):  #108 (line in Coconut source)
                _coconut_case_x_1 = self.x  #108 (line in Coconut source)
                return encode(_coconut_case_x_1)  #108 (line in Coconut source)


            raise _coconut.NotImplementedError  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        @_coconut_tco  #105 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #105 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #105 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #105 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
            if not _coconut_match_check_0:  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ExpireOptsTime):  #107 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ExpireOptsTime and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, ExpireOptsTime, 'ExpireOptsTime', 1)  #107 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    x = _coconut_match_set_name_x  #107 (line in Coconut source)

                    return _coconut_tail_call_of(encode)(x)  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ExpireOptsValue):  #108 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ExpireOptsValue and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, ExpireOptsValue, 'ExpireOptsValue', 1)  #108 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #108 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    x = _coconut_match_set_name_x  #108 (line in Coconut source)

                    return _coconut_tail_call_of(encode)(x)  #108 (line in Coconut source)



            if _coconut_match_check_0 is False:  #105 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #97 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExpireOpts = _coconut.class_named(_coconut_py_str('ExpireOpts'))(_coconut_union_ExpireOpts)  #97 (line in Coconut source)
class ExpireOptsTime(_coconut_union_ExpireOpts, _coconut.NamedTuple("ExpireOptsTime", [("x", 'Condition')]), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('x',)  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        x: Condition  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #101 (line in Coconut source)
class ExpireOptsValue(_coconut_union_ExpireOpts, _coconut.NamedTuple("ExpireOptsValue", [("x", 'SizeCondition')]), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('x',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        x: SizeCondition  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #102 (line in Coconut source)

if TYPE_CHECKING:  #97 (line in Coconut source)
    ExpireOpts = ExpireOptsTime | ExpireOptsValue  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _coconut_union_ExpireOpts.__union_variants__ = (ExpireOptsTime, ExpireOptsValue)  #97 (line in Coconut source)
    _coconut_union_ExpireOpts.__union__ = _coconut_union_ExpireOpts  #97 (line in Coconut source)
    ExpireOpts = _coconut_union_ExpireOpts  #97 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def expireat(key: ByteString, timestamp: int) -> Returning[bool]:  #111 (line in Coconut source)
    """
    expireat :: RedisCtx m f => ByteString -> Integer -> m (f Bool)
    -- set the expiration for a key as a UNIX timestamp
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["EXPIREAT", key, timestamp])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expireat)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def expireatOpts(key: ByteString, timestamp: int, opts: ExpireOpts) -> Returning[bool]:  #119 (line in Coconut source)
    """
    expireatOpts :: RedisCtx m f => ByteString -> Integer -> ExpireOpts -> m (f Bool)
    -- set the expiration for a key as a UNIX timestamp
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["EXPIREAT", key, timestamp, opts])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expireatOpts)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def keys(pattern: ByteString) -> Returning[_coconut.typing.Sequence[bytes]]:  #127 (line in Coconut source)
    """
    keys :: RedisCtx m f => ByteString -> m (f [ByteString])
    -- find all keys matching the given pattern
    """  #131 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #132 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_0], ["KEYS", pattern])  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #127 (line in Coconut source)


class _coconut_union_MigrateAuth(_coconut.union_base):  #135 (line in Coconut source)
    """
    data MigrateAuth = MigrateAuth ByteString | MigrateAuth2 ByteString ByteString
    -- (Haskell's MigrateAuth constructor is MigrateAuth1 here)
    """  #139 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MigrateAuth1], _coconut.typing.Type[MigrateAuth2]], ...]]'  #135 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MigrateAuth]]'  #135 (line in Coconut source)
    else:  #135 (line in Coconut source)
        _coconut_union_variants = ('MigrateAuth1', 'MigrateAuth2')  #135 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MigrateAuth = _coconut.class_named(_coconut_py_str('MigrateAuth'))(_coconut_union_MigrateAuth)  #135 (line in Coconut source)
class MigrateAuth1(_coconut_union_MigrateAuth, _coconut.NamedTuple("MigrateAuth1", [("password", 'ByteString')]), _coconut.union_variant):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('password',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        password: ByteString  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (password,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('password',))  #140 (line in Coconut source)
class MigrateAuth2(_coconut_union_MigrateAuth, _coconut.NamedTuple("MigrateAuth2", [("user", 'ByteString'), ("password", 'ByteString')]), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('user', 'password')  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        user: ByteString  #141 (line in Coconut source)
        password: ByteString  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user, password,) = _coconut.data_field_getters(2)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user', 'password'))  #141 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    MigrateAuth = MigrateAuth1 | MigrateAuth2  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    _coconut_union_MigrateAuth.__union_variants__ = (MigrateAuth1, MigrateAuth2)  #135 (line in Coconut source)
    _coconut_union_MigrateAuth.__union__ = _coconut_union_MigrateAuth  #135 (line in Coconut source)
    MigrateAuth = _coconut_union_MigrateAuth  #135 (line in Coconut source)

class MigrateOpts(_coconut.NamedTuple("MigrateOpts", [("migrateCopy", 'bool'), ("migrateReplace", 'bool'), ("migrateAuth", 'Maybe[MigrateAuth]')])):  #144 (line in Coconut source)
    """
    data MigrateOpts = MigrateOpts {..}
    -- options for the migrate command
    """  #152 (line in Coconut source)


    #: defaultMigrateOpts :: MigrateOpts
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('migrateCopy', 'migrateReplace', 'migrateAuth')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        migrateCopy: bool  #144 (line in Coconut source)
        migrateReplace: bool  #144 (line in Coconut source)
        migrateAuth: Maybe[MigrateAuth]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (migrateCopy, migrateReplace, migrateAuth,) = _coconut.data_field_getters(3)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    def __new__(cls,  #144 (line in Coconut source)
        migrateCopy: bool=False,  #145 (line in Coconut source)
        migrateReplace: bool=False,  #146 (line in Coconut source)
        migrateAuth: Maybe[MigrateAuth]=nothing):  #147 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (migrateCopy, migrateReplace, migrateAuth))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #144 (line in Coconut source)
        _field_defaults = {"migrateCopy": __new__.__defaults__[0], "migrateReplace": __new__.__defaults__[1], "migrateAuth": __new__.__defaults__[2]}  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('migrateCopy', 'migrateReplace', 'migrateAuth'))  #144 (line in Coconut source)

defaultMigrateOpts: MigrateOpts = MigrateOpts()  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def migrate(  #159 (line in Coconut source)
    host: ByteString,  #160 (line in Coconut source)
    port: ByteString,  #161 (line in Coconut source)
    key: ByteString,  #162 (line in Coconut source)
    destinationDb: int,  #163 (line in Coconut source)
    timeout: int  #164 (line in Coconut source)
    ) -> Returning[Status]:  #165 (line in Coconut source)
    """
    migrate :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer -> Integer -> m (f Status)
    -- atomically transfer a key from a Redis instance to another one
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["MIGRATE", host, port, key, destinationDb, timeout])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(migrate)  #159 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def migrateMultiple(  #173 (line in Coconut source)
    host: ByteString,  #174 (line in Coconut source)
    port: ByteString,  #175 (line in Coconut source)
    destinationDb: int,  #176 (line in Coconut source)
    timeout: int,  #177 (line in Coconut source)
    opts: MigrateOpts,  #178 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString]  #179 (line in Coconut source)
    ) -> Returning[Status]:  #180 (line in Coconut source)
    """
    migrateMultiple :: RedisCtx m f => ByteString -> ByteString -> Integer -> Integer -> MigrateOpts
        -> [ByteString] -> m (f Status)
    -- atomically transfer keys from a Redis instance to another one
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, [  #186 (line in Coconut source)
        "MIGRATE",  #187 (line in Coconut source)
        host,  #188 (line in Coconut source)
        port,  #189 (line in Coconut source)
        "",  #190 (line in Coconut source)
        destinationDb,  #191 (line in Coconut source)
        timeout,  #192 (line in Coconut source)
        *maybe([], migrateAuthToArgs, opts.migrateAuth),  #193 (line in Coconut source)
        *flag(opts.migrateCopy, "COPY"),  #194 (line in Coconut source)
        *flag(opts.migrateReplace, "REPLACE"),  #195 (line in Coconut source)
        "KEYS",  #196 (line in Coconut source)
        *keys])  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(migrateMultiple)  #173 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    def migrateAuthToArgs(auth: MigrateAuth) -> T.List[T.Any]:  #201 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #201 (line in Coconut source)
            if _coconut.isinstance(auth, MigrateAuth1) or _coconut.isinstance(auth, MigrateAuth2):  #201 (line in Coconut source)
                pass  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(auth)  #201 (line in Coconut source)
        if _coconut.isinstance(auth, MigrateAuth1):  #203 (line in Coconut source)
            _coconut_case_password_0 = auth.password  #203 (line in Coconut source)
            return ["AUTH", _coconut_case_password_0]  #203 (line in Coconut source)
        if _coconut.isinstance(auth, MigrateAuth2):  #204 (line in Coconut source)
            user = auth.user  #204 (line in Coconut source)
            _coconut_case_password_1 = auth.password  #204 (line in Coconut source)
            return ["AUTH2", user, _coconut_case_password_1]  #204 (line in Coconut source)


        raise _coconut.NotImplementedError  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_match_params('1 auth', {"auth": 'MigrateAuth', "return": 'T.List[T.Any]'})  #201 (line in Coconut source)
    def migrateAuthToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_1:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MigrateAuth1):  #203 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MigrateAuth1 and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, MigrateAuth1, 'MigrateAuth1', 1)  #203 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_password = _coconut_match_temp_5[0]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                password = _coconut_match_set_name_password  #203 (line in Coconut source)

                return ["AUTH", password]  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, MigrateAuth2):  #204 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is MigrateAuth2 and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, MigrateAuth2, 'MigrateAuth2', 2)  #204 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #204 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_7[0]  #204 (line in Coconut source)
                        _coconut_match_set_name_password = _coconut_match_temp_7[1]  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                user = _coconut_match_set_name_user  #204 (line in Coconut source)
                password = _coconut_match_set_name_password  #204 (line in Coconut source)

                return ["AUTH2", user, password]  #204 (line in Coconut source)



        if _coconut_match_check_1 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def migrateAuthToArgs', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




@_coconut_tco  #207 (line in Coconut source)
def move(key: ByteString, db: int) -> Returning[bool]:  #207 (line in Coconut source)
    """
    move :: RedisCtx m f => ByteString -> Integer -> m (f Bool)
    -- move a key to another database
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["MOVE", key, db])  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(move)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def objectRefcount(key: ByteString) -> Returning[int]:  #215 (line in Coconut source)
    """
    objectRefcount :: RedisCtx m f => ByteString -> m (f Integer)
    -- inspect the internals of Redis objects
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["OBJECT", "refcount", key])  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objectRefcount)  #215 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def objectEncoding(key: ByteString) -> Returning[bytes]:  #223 (line in Coconut source)
    """
    objectEncoding :: RedisCtx m f => ByteString -> m (f ByteString)
    -- inspect the internals of Redis objects
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["OBJECT", "encoding", key])  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objectEncoding)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def objectIdletime(key: ByteString) -> Returning[int]:  #231 (line in Coconut source)
    """
    objectIdletime :: RedisCtx m f => ByteString -> m (f Integer)
    -- inspect the internals of Redis objects
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["OBJECT", "idletime", key])  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objectIdletime)  #231 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def persist(key: ByteString) -> Returning[bool]:  #239 (line in Coconut source)
    """
    persist :: RedisCtx m f => ByteString -> m (f Bool)
    -- remove the expiration from a key
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["PERSIST", key])  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persist)  #239 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def expiretime(key: ByteString) -> Returning[int]:  #247 (line in Coconut source)
    """
    expiretime :: RedisCtx m f => ByteString -> m (f Integer)
    -- returns the expiration time of a key as a Unix timestamp
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["EXPIRETIME", key])  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expiretime)  #247 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def pexpire(key: ByteString, milliseconds: int) -> Returning[bool]:  #255 (line in Coconut source)
    """
    pexpire :: RedisCtx m f => ByteString -> Integer -> m (f Bool)
    -- set a key's time to live in milliseconds
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["PEXPIRE", key, milliseconds])  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pexpire)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def pexpiretime(key: ByteString) -> Returning[int]:  #263 (line in Coconut source)
    """
    pexpiretime :: RedisCtx m f => ByteString -> m (f Integer)
    -- returns the expiration time of a key as a Unix timestamp in milliseconds
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["PEXPIRETIME", key])  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pexpiretime)  #263 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def pexpireat(key: ByteString, millisecondsTimestamp: int) -> Returning[bool]:  #271 (line in Coconut source)
    """
    pexpireat :: RedisCtx m f => ByteString -> Integer -> m (f Bool)
    -- set the expiration for a key as a UNIX timestamp specified in milliseconds
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["PEXPIREAT", key, millisecondsTimestamp])  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pexpireat)  #271 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def pexpireatOpts(  #279 (line in Coconut source)
    key: ByteString,  #280 (line in Coconut source)
    millisecondsTimestamp: int,  #281 (line in Coconut source)
    opts: ExpireOpts  #282 (line in Coconut source)
    ) -> Returning[bool]:  #283 (line in Coconut source)
    """
    pexpireatOpts :: RedisCtx m f => ByteString -> Integer -> ExpireOpts -> m (f Bool)
    -- set the expiration for a key as a UNIX timestamp specified in milliseconds
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["PEXPIREAT", key, millisecondsTimestamp, opts])  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pexpireatOpts)  #279 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def pttl(key: ByteString) -> Returning[int]:  #291 (line in Coconut source)
    """
    pttl :: RedisCtx m f => ByteString -> m (f Integer)
    -- get the time to live for a key in milliseconds
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["PTTL", key])  #296 (line in Coconut source)


#: randomkey :: RedisCtx m f => m (f (Maybe ByteString))
#:  -- return a random key from the keyspace
if not TYPE_CHECKING: _coconut_lazy_annotate_def(pttl)  #291 (line in Coconut source)


randomkey: Returning[Maybe[bytes]] = sendRequest(Maybe[bytes], ["RANDOMKEY",])  #301 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #301 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def rename(key: ByteString, newkey: ByteString) -> Returning[Status]:  #304 (line in Coconut source)
    """
    rename :: RedisCtx m f => ByteString -> ByteString -> m (f Status)
    -- rename a key
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["RENAME", key, newkey])  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rename)  #304 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def renamenx(key: ByteString, newkey: ByteString) -> Returning[bool]:  #312 (line in Coconut source)
    """
    renamenx :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- rename a key, only if the new key does not exist
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["RENAMENX", key, newkey])  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renamenx)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def restore(  #320 (line in Coconut source)
    key: ByteString,  #321 (line in Coconut source)
    timeToLive: int,  #322 (line in Coconut source)
    serializedValue: ByteString  #323 (line in Coconut source)
    ) -> Returning[Status]:  #324 (line in Coconut source)
    """
    restore :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Status)
    -- create a key using the provided serialized value, previously obtained using
    --  DUMP
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["RESTORE", key, timeToLive, serializedValue])  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restore)  #320 (line in Coconut source)


class RestoreOpts(_coconut.NamedTuple("RestoreOpts", [("restoreOptsReplace", 'bool'), ("restoreOptsAbsTTL", 'bool'), ("restoreOptsIdle", 'Maybe[int]'), ("restoreOptsFreq", 'Maybe[int]')])):  #333 (line in Coconut source)
    """
    data RestoreOpts = RestoreOpts {..}
    """  #341 (line in Coconut source)


    __slots__ = ()  #333 (line in Coconut source)
    _coconut_is_data = True  #333 (line in Coconut source)
    __match_args__ = ('restoreOptsReplace', 'restoreOptsAbsTTL', 'restoreOptsIdle', 'restoreOptsFreq')  #333 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #333 (line in Coconut source)
    def __eq__(self, other):  #333 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #333 (line in Coconut source)
    def __hash__(self):  #333 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #333 (line in Coconut source)
    if not TYPE_CHECKING:  #333 (line in Coconut source)
        restoreOptsReplace: bool  #333 (line in Coconut source)
        restoreOptsAbsTTL: bool  #333 (line in Coconut source)
        restoreOptsIdle: Maybe[int]  #333 (line in Coconut source)
        restoreOptsFreq: Maybe[int]  #333 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #333 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #333 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #333 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #333 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #333 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (restoreOptsReplace, restoreOptsAbsTTL, restoreOptsIdle, restoreOptsFreq,) = _coconut.data_field_getters(4)  #333 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #333 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('restoreOptsReplace', 'restoreOptsAbsTTL', 'restoreOptsIdle', 'restoreOptsFreq'))  #333 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def _restoreOpts(  #344 (line in Coconut source)
    key: ByteString,  #345 (line in Coconut source)
    timeToLive: int,  #346 (line in Coconut source)
    serializedValue: ByteString,  #347 (line in Coconut source)
    opts: RestoreOpts  #348 (line in Coconut source)
    ) -> Returning[Status]:  #349 (line in Coconut source)
    """
    restoreOpts :: RedisCtx m f => ByteString -> Integer -> ByteString -> RestoreOpts -> m (f Status)
    -- create a key using the provided serialized value, previously obtained using
    --  DUMP
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #355 (line in Coconut source)
        Status, [  #356 (line in Coconut source)
            "RESTORE",  #358 (line in Coconut source)
            key,  #359 (line in Coconut source)
            timeToLive,  #360 (line in Coconut source)
            serializedValue,  #361 (line in Coconut source)
            *flag(opts.restoreOptsReplace, "REPLACE"),  #362 (line in Coconut source)
            *flag(opts.restoreOptsAbsTTL, "ABSTTL"),  #363 (line in Coconut source)
            *option(opts.restoreOptsIdle, "IDLE"),  #364 (line in Coconut source)
            *option(opts.restoreOptsFreq, "FREQ")])  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_restoreOpts)  #344 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def restoreReplace(  #370 (line in Coconut source)
    key: ByteString,  #371 (line in Coconut source)
    timeToLive: int,  #372 (line in Coconut source)
    serializedValue: ByteString  #373 (line in Coconut source)
    ) -> Returning[Status]:  #374 (line in Coconut source)
    """
    restoreReplace :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Status)
    -- create a key using the provided serialized value, previously obtained using
    --  DUMP
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["RESTORE", key, timeToLive, serializedValue, "REPLACE"])  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restoreReplace)  #370 (line in Coconut source)


class Cursor(_coconut.NamedTuple("Cursor", [("cursor", 'bytes')])):  #383 (line in Coconut source)
    """
    newtype Cursor = Cursor ByteString
    -- where a scan goes on from
    """  #387 (line in Coconut source)

    __slots__ = ()  #383 (line in Coconut source)
    _coconut_is_data = True  #383 (line in Coconut source)
    __match_args__ = ('cursor',)  #383 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #383 (line in Coconut source)
    def __eq__(self, other):  #383 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #383 (line in Coconut source)
    def __hash__(self):  #383 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        cursor: bytes  #383 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #383 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #383 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #383 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #383 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #383 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cursor,) = _coconut.data_field_getters(1)  #383 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #383 (line in Coconut source)

    def __encode__(self) -> bytes:  #389 (line in Coconut source)
        return self.cursor  #389 (line in Coconut source)


    @staticmethod  #391 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, Cursor]:  #392 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Cursor, decode(bytes, r))  #392 (line in Coconut source)


    #: cursor0 :: Cursor
    #:  -- where scanning starts, and what it ends with

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cursor',))  #392 (line in Coconut source)

cursor0: Cursor = Cursor(b"0")  #397 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #397 (line in Coconut source)


class ScanOpts(_coconut.NamedTuple("ScanOpts", [("scanMatch", 'Maybe[ByteString]'), ("scanCount", 'Maybe[int]')])):  #400 (line in Coconut source)
    """
    data ScanOpts = ScanOpts {..}
    """  #403 (line in Coconut source)


    #: defaultScanOpts :: ScanOpts
    __slots__ = ()  #400 (line in Coconut source)
    _coconut_is_data = True  #400 (line in Coconut source)
    __match_args__ = ('scanMatch', 'scanCount')  #400 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #400 (line in Coconut source)
    def __eq__(self, other):  #400 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #400 (line in Coconut source)
    def __hash__(self):  #400 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #400 (line in Coconut source)
    if not TYPE_CHECKING:  #400 (line in Coconut source)
        scanMatch: Maybe[ByteString]  #400 (line in Coconut source)
        scanCount: Maybe[int]  #400 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #400 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #400 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #400 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #400 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #400 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scanMatch, scanCount,) = _coconut.data_field_getters(2)  #400 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #400 (line in Coconut source)
    def __new__(cls, scanMatch: Maybe[ByteString]=nothing, scanCount: Maybe[int]=nothing):  #400 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (scanMatch, scanCount))  #400 (line in Coconut source)
    if not TYPE_CHECKING:  #400 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #400 (line in Coconut source)
        _field_defaults = {"scanMatch": __new__.__defaults__[0], "scanCount": __new__.__defaults__[1]}  #400 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scanMatch', 'scanCount'))  #400 (line in Coconut source)

defaultScanOpts: ScanOpts = ScanOpts()  #407 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #407 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def scan(cursor: Cursor) -> Returning[(_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[bytes]])]:  #410 (line in Coconut source)
    """
    scan :: RedisCtx m f => Cursor -> m (f (Cursor, [ByteString]))
    -- incrementally iterate the keys space
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(scanOpts)(cursor, defaultScanOpts, nothing)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #410 (line in Coconut source)


def _addScanOpts(cmd: _coconut.typing.Sequence[T.Any], opts: ScanOpts) -> T.List[T.Any]:  #418 (line in Coconut source)
    return [*cmd, *option(opts.scanMatch, "MATCH"), *option(opts.scanCount, "COUNT")]  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addScanOpts)  #418 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def scanOpts(  #422 (line in Coconut source)
    cursor: Cursor,  #423 (line in Coconut source)
    opts: ScanOpts,  #424 (line in Coconut source)
    kind: Maybe[ByteString]  #425 (line in Coconut source)
    ) -> Returning[(_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[bytes]])]:  #426 (line in Coconut source)
    """
    scanOpts :: RedisCtx m f => Cursor -> ScanOpts -> Maybe ByteString -> m (f (Cursor, [ByteString]))
    -- incrementally iterate the keys space
    """  #430 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (  #431 (line in Coconut source)
        _coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[bytes]])  #432 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['(_coconut.tuple[Cursor, _coconut.typing.Sequence[bytes]])', _coconut_type_expr_1],  #431 (line in Coconut source)
        [*_addScanOpts(["SCAN", cursor], opts), *option(kind, "TYPE")])  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanOpts)  #422 (line in Coconut source)


class _coconut_union_SortOrder(_coconut.union_base):  #437 (line in Coconut source)
    """
    data SortOrder = Asc | Desc
    """  #440 (line in Coconut source)
    __slots__ = ()  #437 (line in Coconut source)
    if TYPE_CHECKING:  #437 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Asc], _coconut.typing.Type[Desc]], ...]]'  #437 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SortOrder]]'  #437 (line in Coconut source)
    else:  #437 (line in Coconut source)
        _coconut_union_variants = ('Asc', 'Desc')  #437 (line in Coconut source)

    if TYPE_CHECKING:  #445 (line in Coconut source)
        def __encode__(self: SortOrder) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #445 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #445 (line in Coconut source)
                if _coconut.isinstance(self, Asc) or _coconut.isinstance(self, Desc):  #445 (line in Coconut source)
                    pass  #445 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #445 (line in Coconut source)
            if _coconut.isinstance(self, Asc):  #447 (line in Coconut source)
                return b"ASC"  #447 (line in Coconut source)
            if _coconut.isinstance(self, Desc):  #448 (line in Coconut source)
                return b"DESC"  #448 (line in Coconut source)


            raise _coconut.NotImplementedError  #445 (line in Coconut source)
    else:  #445 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #445 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #445 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #445 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #445 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
            if not _coconut_match_check_2:  #447 (line in Coconut source)
                if _coconut_match_args_len == 1:  #447 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #447 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Asc):  #447 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Asc and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, Asc, 'Asc', 0)  #447 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #447 (line in Coconut source)
                            if not _coconut_match_kwargs:  #447 (line in Coconut source)
                                _coconut_match_check_2 = True  #447 (line in Coconut source)
                if _coconut_match_check_2:  #447 (line in Coconut source)

                    return b"ASC"  #447 (line in Coconut source)

            if not _coconut_match_check_2:  #448 (line in Coconut source)
                if _coconut_match_args_len == 1:  #448 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #448 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Desc):  #448 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Desc and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Desc, 'Desc', 0)  #448 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #448 (line in Coconut source)
                            if not _coconut_match_kwargs:  #448 (line in Coconut source)
                                _coconut_match_check_2 = True  #448 (line in Coconut source)
                if _coconut_match_check_2:  #448 (line in Coconut source)

                    return b"DESC"  #448 (line in Coconut source)



            if _coconut_match_check_2 is False:  #445 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #437 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SortOrder = _coconut.class_named(_coconut_py_str('SortOrder'))(_coconut_union_SortOrder)  #437 (line in Coconut source)
class Asc(_coconut_union_SortOrder, _coconut.collections.namedtuple("Asc", ()), _coconut.union_variant):  #441 (line in Coconut source)
    __slots__ = ()  #441 (line in Coconut source)
    _coconut_is_data = True  #441 (line in Coconut source)
    __match_args__ = ()  #441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #441 (line in Coconut source)
    def __eq__(self, other):  #441 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #441 (line in Coconut source)
    def __hash__(self):  #441 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #441 (line in Coconut source)
    if not TYPE_CHECKING:  #441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #441 (line in Coconut source)

class Desc(_coconut_union_SortOrder, _coconut.collections.namedtuple("Desc", ()), _coconut.union_variant):  #442 (line in Coconut source)
    __slots__ = ()  #442 (line in Coconut source)
    _coconut_is_data = True  #442 (line in Coconut source)
    __match_args__ = ()  #442 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #442 (line in Coconut source)
    def __eq__(self, other):  #442 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #442 (line in Coconut source)
    def __hash__(self):  #442 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #442 (line in Coconut source)
    if not TYPE_CHECKING:  #442 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #442 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #442 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #442 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #442 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #442 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #442 (line in Coconut source)


if TYPE_CHECKING:  #437 (line in Coconut source)
    SortOrder = Asc | Desc  #437 (line in Coconut source)
else:  #437 (line in Coconut source)
    _coconut_union_SortOrder.__union_variants__ = (Asc, Desc)  #437 (line in Coconut source)
    _coconut_union_SortOrder.__union__ = _coconut_union_SortOrder  #437 (line in Coconut source)
    SortOrder = _coconut_union_SortOrder  #437 (line in Coconut source)

class SortOpts(_coconut.NamedTuple("SortOpts", [("sortBy", 'Maybe[ByteString]'), ("sortLimit", '(_coconut.typing.Tuple[int, int])'), ("sortGet", '_coconut.typing.Sequence[ByteString]'), ("sortOrder", 'SortOrder'), ("sortAlpha", 'bool')])):  #451 (line in Coconut source)
    """
    data SortOpts = SortOpts {..}
    -- options for the sort command
    """  #461 (line in Coconut source)


    #: defaultSortOpts :: SortOpts
    __slots__ = ()  #451 (line in Coconut source)
    _coconut_is_data = True  #451 (line in Coconut source)
    __match_args__ = ('sortBy', 'sortLimit', 'sortGet', 'sortOrder', 'sortAlpha')  #451 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #451 (line in Coconut source)
    def __eq__(self, other):  #451 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #451 (line in Coconut source)
    def __hash__(self):  #451 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #451 (line in Coconut source)
    if not TYPE_CHECKING:  #451 (line in Coconut source)
        sortBy: Maybe[ByteString]  #451 (line in Coconut source)
        sortLimit: (_coconut.typing.Tuple[int, int])  #451 (line in Coconut source)
        sortGet: _coconut.typing.Sequence[ByteString]  #451 (line in Coconut source)
        sortOrder: SortOrder  #451 (line in Coconut source)
        sortAlpha: bool  #451 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #451 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #451 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #451 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #451 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #451 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sortBy, sortLimit, sortGet, sortOrder, sortAlpha,) = _coconut.data_field_getters(5)  #451 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #451 (line in Coconut source)
    def __new__(cls,  #451 (line in Coconut source)
        sortBy: Maybe[ByteString]=nothing,  #452 (line in Coconut source)
        sortLimit: (_coconut.typing.Tuple[int, int])=(0, -1),  #453 (line in Coconut source)
        sortGet: _coconut.typing.Sequence[ByteString]=[],  #454 (line in Coconut source)
        sortOrder: SortOrder=Asc(),  #455 (line in Coconut source)
        sortAlpha: bool=False):  #456 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sortBy, sortLimit, sortGet, sortOrder, sortAlpha))  #451 (line in Coconut source)
    if not TYPE_CHECKING:  #451 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #451 (line in Coconut source)
        _field_defaults = {"sortBy": __new__.__defaults__[0], "sortLimit": __new__.__defaults__[1], "sortGet": __new__.__defaults__[2], "sortOrder": __new__.__defaults__[3], "sortAlpha": __new__.__defaults__[4]}  #451 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sortBy', 'sortLimit', 'sortGet', 'sortOrder', 'sortAlpha'))  #451 (line in Coconut source)

defaultSortOpts: SortOpts = SortOpts()  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #465 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #468 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def _sortInternal(  #468 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #469 (line in Coconut source)
    key: ByteString,  #470 (line in Coconut source)
    opts: SortOpts,  #471 (line in Coconut source)
    destination: Maybe[ByteString]  #472 (line in Coconut source)
    ) -> Returning[_coconut_typevar_A_0]:  #473 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(tp, [  #474 (line in Coconut source)
        "SORT",  #475 (line in Coconut source)
        key,  #476 (line in Coconut source)
        *option(opts.sortBy, "BY"),  #477 (line in Coconut source)
        "LIMIT",  #478 (line in Coconut source)
        *opts.sortLimit,  #479 (line in Coconut source)
        *flatten((("GET", pattern) for pattern in opts.sortGet)),  #480 (line in Coconut source)
        opts.sortOrder,  #481 (line in Coconut source)
        *flag(opts.sortAlpha, "ALPHA"),  #482 (line in Coconut source)
        *option(destination, "STORE")])  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sortInternal)  #468 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def sort(key: ByteString, opts: SortOpts) -> Returning[_coconut.typing.Sequence[bytes]]:  #487 (line in Coconut source)
    """
    sort :: RedisCtx m f => ByteString -> SortOpts -> m (f [ByteString])
    -- sort the elements in a list, set or sorted set
    """  #491 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #492 (line in Coconut source)
    return _coconut_tail_call_of(_sortInternal)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_2], key, opts, nothing)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #487 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def sortStore(key: ByteString, dest: ByteString, opts: SortOpts) -> Returning[int]:  #495 (line in Coconut source)
    """
    sortStore :: RedisCtx m f => ByteString -> ByteString -> SortOpts -> m (f Integer)
    -- sort the elements in a list, set or sorted set, and store them
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(_sortInternal)(int, key, opts, Just(dest))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortStore)  #495 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def ttl(key: ByteString) -> Returning[int]:  #503 (line in Coconut source)
    """
    ttl :: RedisCtx m f => ByteString -> m (f Integer)
    -- get the time to live for a key
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["TTL", key])  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ttl)  #503 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def getType(key: ByteString) -> Returning[RedisType]:  #511 (line in Coconut source)
    """
    getType :: RedisCtx m f => ByteString -> m (f RedisType)
    -- determine the type stored at key
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(RedisType, ["TYPE", key])  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getType)  #511 (line in Coconut source)


__all__ = [  #519 (line in Coconut source)
    "copy",  #520 (line in Coconut source)
    "copyOpts",  #521 (line in Coconut source)
    "CopyOpts",  #522 (line in Coconut source)
    "defaultCopyOpts",  #523 (line in Coconut source)
    "del_",  #524 (line in Coconut source)
    "dump",  #525 (line in Coconut source)
    "exists",  #526 (line in Coconut source)
    "expire",  #527 (line in Coconut source)
    "expireOpts",  #528 (line in Coconut source)
    "ExpireOpts",  #529 (line in Coconut source)
    "ExpireOptsTime",  #530 (line in Coconut source)
    "ExpireOptsValue",  #531 (line in Coconut source)
    "expireat",  #532 (line in Coconut source)
    "expireatOpts",  #533 (line in Coconut source)
    "keys",  #534 (line in Coconut source)
    "MigrateAuth",  #535 (line in Coconut source)
    "MigrateAuth1",  #536 (line in Coconut source)
    "MigrateAuth2",  #537 (line in Coconut source)
    "MigrateOpts",  #538 (line in Coconut source)
    "defaultMigrateOpts",  #539 (line in Coconut source)
    "migrate",  #540 (line in Coconut source)
    "migrateMultiple",  #541 (line in Coconut source)
    "move",  #542 (line in Coconut source)
    "objectRefcount",  #543 (line in Coconut source)
    "objectEncoding",  #544 (line in Coconut source)
    "objectIdletime",  #545 (line in Coconut source)
    "persist",  #546 (line in Coconut source)
    "expiretime",  #547 (line in Coconut source)
    "pexpire",  #548 (line in Coconut source)
    "pexpiretime",  #549 (line in Coconut source)
    "pexpireat",  #550 (line in Coconut source)
    "pexpireatOpts",  #551 (line in Coconut source)
    "pttl",  #552 (line in Coconut source)
    "randomkey",  #553 (line in Coconut source)
    "rename",  #554 (line in Coconut source)
    "renamenx",  #555 (line in Coconut source)
    "restore",  #556 (line in Coconut source)
    "RestoreOpts",  #557 (line in Coconut source)
    "restoreReplace",  #558 (line in Coconut source)
    "Cursor",  #559 (line in Coconut source)
    "cursor0",  #560 (line in Coconut source)
    "ScanOpts",  #561 (line in Coconut source)
    "defaultScanOpts",  #562 (line in Coconut source)
    "scan",  #563 (line in Coconut source)
    "scanOpts",  #564 (line in Coconut source)
    "SortOrder",  #565 (line in Coconut source)
    "Asc",  #566 (line in Coconut source)
    "Desc",  #567 (line in Coconut source)
    "SortOpts",  #568 (line in Coconut source)
    "defaultSortOpts",  #569 (line in Coconut source)
    "sort",  #570 (line in Coconut source)
    "sortStore",  #571 (line in Coconut source)
    "ttl",  #572 (line in Coconut source)
    "getType"]  #573 (line in Coconut source)
