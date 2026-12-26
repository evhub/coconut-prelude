#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9969b14e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Hashes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Hashes: hashes, which have fields and their values.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import _addScanOpts  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import Cursor  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import defaultScanOpts  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import ExpireOpts  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import ScanOpts  #9 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #12 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #12 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #13 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #14 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #14 (line in Coconut source)
from prelude.Database.Redis.Types import enumerated  #14 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #14 (line in Coconut source)
from prelude.Database.Redis.Types import option  #14 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #14 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def hdel(key: ByteString, fields: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #19 (line in Coconut source)
    """
    hdel :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- delete one or more hash fields
    """  #23 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["HDEL", key, *fields])  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hdel)  #19 (line in Coconut source)


class _coconut_union_HashFieldExpirationStatus(_coconut.union_base):  #27 (line in Coconut source)
    """
    data HashFieldExpirationStatus = HashFieldExpirationNoSuchField |
        HashFieldExpirationConditionNotMet | HashFieldExpirationSet |
        HashFieldExpirationDeleted
    """  #32 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HashFieldExpirationNoSuchField], _coconut.typing.Type[HashFieldExpirationConditionNotMet], _coconut.typing.Type[HashFieldExpirationSet], _coconut.typing.Type[HashFieldExpirationDeleted]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HashFieldExpirationStatus]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('HashFieldExpirationNoSuchField', 'HashFieldExpirationConditionNotMet', 'HashFieldExpirationSet', 'HashFieldExpirationDeleted')  #27 (line in Coconut source)

    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, HashFieldExpirationStatus]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(enumerated)(_EXPIRATION, r)  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HashFieldExpirationStatus = _coconut.class_named(_coconut_py_str('HashFieldExpirationStatus'))(_coconut_union_HashFieldExpirationStatus)  #27 (line in Coconut source)
class HashFieldExpirationNoSuchField(_coconut_union_HashFieldExpirationStatus, _coconut.collections.namedtuple("HashFieldExpirationNoSuchField", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class HashFieldExpirationConditionNotMet(_coconut_union_HashFieldExpirationStatus, _coconut.collections.namedtuple("HashFieldExpirationConditionNotMet", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class HashFieldExpirationSet(_coconut_union_HashFieldExpirationStatus, _coconut.collections.namedtuple("HashFieldExpirationSet", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class HashFieldExpirationDeleted(_coconut_union_HashFieldExpirationStatus, _coconut.collections.namedtuple("HashFieldExpirationDeleted", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    HashFieldExpirationStatus = HashFieldExpirationNoSuchField | HashFieldExpirationConditionNotMet | HashFieldExpirationSet | HashFieldExpirationDeleted  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_HashFieldExpirationStatus.__union_variants__ = (HashFieldExpirationNoSuchField, HashFieldExpirationConditionNotMet, HashFieldExpirationSet, HashFieldExpirationDeleted)  #27 (line in Coconut source)
    _coconut_union_HashFieldExpirationStatus.__union__ = _coconut_union_HashFieldExpirationStatus  #27 (line in Coconut source)
    HashFieldExpirationStatus = _coconut_union_HashFieldExpirationStatus  #27 (line in Coconut source)

_EXPIRATION: dict[_coconut.typing.Union[int, bytes], HashFieldExpirationStatus] = {  #44 (line in Coconut source)
    -2: HashFieldExpirationNoSuchField(),  #45 (line in Coconut source)
    0: HashFieldExpirationConditionNotMet(),  #46 (line in Coconut source)
    1: HashFieldExpirationSet(),  #47 (line in Coconut source)
    2: HashFieldExpirationDeleted()}  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


class _coconut_union_HashFieldExpirationInfo(_coconut.union_base):  #52 (line in Coconut source)
    """
    data HashFieldExpirationInfo = HashFieldExpirationInfoNoSuchField |
        HashFieldExpirationInfoNoExpiration | HashFieldExpirationInfo Integer
    -- (Haskell's HashFieldExpirationInfo constructor is HashFieldExpirationInfoAt here)
    """  #57 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HashFieldExpirationInfoNoSuchField], _coconut.typing.Type[HashFieldExpirationInfoNoExpiration], _coconut.typing.Type[HashFieldExpirationInfoAt]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HashFieldExpirationInfo]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('HashFieldExpirationInfoNoSuchField', 'HashFieldExpirationInfoNoExpiration', 'HashFieldExpirationInfoAt')  #52 (line in Coconut source)

    @staticmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, HashFieldExpirationInfo]:  #64 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_expiration_info, decode(int, r))  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #52 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HashFieldExpirationInfo = _coconut.class_named(_coconut_py_str('HashFieldExpirationInfo'))(_coconut_union_HashFieldExpirationInfo)  #52 (line in Coconut source)
class HashFieldExpirationInfoNoSuchField(_coconut_union_HashFieldExpirationInfo, _coconut.collections.namedtuple("HashFieldExpirationInfoNoSuchField", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class HashFieldExpirationInfoNoExpiration(_coconut_union_HashFieldExpirationInfo, _coconut.collections.namedtuple("HashFieldExpirationInfoNoExpiration", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class HashFieldExpirationInfoAt(_coconut_union_HashFieldExpirationInfo, _coconut.NamedTuple("HashFieldExpirationInfoAt", [("x", 'int')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('x',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        x: int  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #60 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    HashFieldExpirationInfo = HashFieldExpirationInfoNoSuchField | HashFieldExpirationInfoNoExpiration | HashFieldExpirationInfoAt  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_HashFieldExpirationInfo.__union_variants__ = (HashFieldExpirationInfoNoSuchField, HashFieldExpirationInfoNoExpiration, HashFieldExpirationInfoAt)  #52 (line in Coconut source)
    _coconut_union_HashFieldExpirationInfo.__union__ = _coconut_union_HashFieldExpirationInfo  #52 (line in Coconut source)
    HashFieldExpirationInfo = _coconut_union_HashFieldExpirationInfo  #52 (line in Coconut source)

if TYPE_CHECKING:  #68 (line in Coconut source)
    def _expiration_info(n: int) -> HashFieldExpirationInfo:  #68 (line in Coconut source)

        if n == -2:  #70 (line in Coconut source)
            return HashFieldExpirationInfoNoSuchField()  #70 (line in Coconut source)
        if n == -1:  #71 (line in Coconut source)
            return HashFieldExpirationInfoNoExpiration()  #71 (line in Coconut source)
        return HashFieldExpirationInfoAt(n)  #72 (line in Coconut source)


else:  #68 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'HashFieldExpirationInfo'})  #68 (line in Coconut source)
    def _expiration_info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                if _coconut_match_args[0] == -2:  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)

                return HashFieldExpirationInfoNoSuchField()  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                if _coconut_match_args[0] == -1:  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)

                return HashFieldExpirationInfoNoExpiration()  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #72 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                n = _coconut_match_set_name_n  #72 (line in Coconut source)

                return HashFieldExpirationInfoAt(n)  #72 (line in Coconut source)



        if _coconut_match_check_0 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expiration_info', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




@_coconut_tco  #75 (line in Coconut source)
def hexists(key: ByteString, field: ByteString) -> Returning[bool]:  #75 (line in Coconut source)
    """
    hexists :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- determine if a hash field exists
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["HEXISTS", key, field])  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexists)  #75 (line in Coconut source)


def _hashFieldArgs(fields: _coconut.typing.Sequence[ByteString]) -> T.List[T.Any]:  #83 (line in Coconut source)
    return ["FIELDS", len(fields), *fields]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashFieldArgs)  #83 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def hexpire(  #87 (line in Coconut source)
    key: ByteString,  #88 (line in Coconut source)
    seconds: int,  #89 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString]  #90 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationStatus]]:  #91 (line in Coconut source)
    """
    hexpire :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> m (f
        [HashFieldExpirationStatus])
    -- sets expiration for hash fields using relative time to expire in seconds
    """  #96 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationStatus]  #97 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationStatus]', _coconut_type_expr_0],  #97 (line in Coconut source)
        ["HEXPIRE", key, seconds, *_hashFieldArgs(fields)])  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexpire)  #87 (line in Coconut source)


def _hashFieldExpirationOptsToArgs(opts: ExpireOpts) -> T.List[T.Any]:  #103 (line in Coconut source)
    return [opts,]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashFieldExpirationOptsToArgs)  #103 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def hexpireOpts(  #107 (line in Coconut source)
    key: ByteString,  #108 (line in Coconut source)
    seconds: int,  #109 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString],  #110 (line in Coconut source)
    opts: ExpireOpts  #111 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationStatus]]:  #112 (line in Coconut source)
    """
    hexpireOpts :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> ExpireOpts -> m
        (f [HashFieldExpirationStatus])
    -- sets expiration for hash fields using relative time to expire in seconds
    """  #117 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationStatus]  #118 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationStatus]', _coconut_type_expr_1], [  #118 (line in Coconut source)
            "HEXPIRE",  #121 (line in Coconut source)
            key,  #122 (line in Coconut source)
            seconds,  #123 (line in Coconut source)
            *_hashFieldExpirationOptsToArgs(opts),  #124 (line in Coconut source)
            *_hashFieldArgs(fields)])  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexpireOpts)  #107 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def hexpireat(  #130 (line in Coconut source)
    key: ByteString,  #131 (line in Coconut source)
    unixTimeSeconds: int,  #132 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString]  #133 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationStatus]]:  #134 (line in Coconut source)
    """
    hexpireat :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> m (f
        [HashFieldExpirationStatus])
    -- sets expiration for hash fields using an absolute Unix timestamp in seconds
    """  #139 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationStatus]  #140 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationStatus]', _coconut_type_expr_2],  #140 (line in Coconut source)
        ["HEXPIREAT", key, unixTimeSeconds, *_hashFieldArgs(fields)])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexpireat)  #130 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def hexpireatOpts(  #146 (line in Coconut source)
    key: ByteString,  #147 (line in Coconut source)
    unixTimeSeconds: int,  #148 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString],  #149 (line in Coconut source)
    opts: ExpireOpts  #150 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationStatus]]:  #151 (line in Coconut source)
    """
    hexpireatOpts :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> ExpireOpts ->
        m (f [HashFieldExpirationStatus])
    -- sets expiration for hash fields using an absolute Unix timestamp in seconds
    """  #156 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationStatus]  #157 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationStatus]', _coconut_type_expr_3], [  #157 (line in Coconut source)
            "HEXPIREAT",  #160 (line in Coconut source)
            key,  #161 (line in Coconut source)
            unixTimeSeconds,  #162 (line in Coconut source)
            *_hashFieldExpirationOptsToArgs(opts),  #163 (line in Coconut source)
            *_hashFieldArgs(fields)])  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexpireatOpts)  #146 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def hexpiretime(  #169 (line in Coconut source)
    key: ByteString,  #170 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString]  #171 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationInfo]]:  #172 (line in Coconut source)
    """
    hexpiretime :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [HashFieldExpirationInfo])
    -- returns the expiration time of hash fields as a Unix timestamp in seconds
    """  #176 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationInfo]  #177 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationInfo]', _coconut_type_expr_4]  #177 (line in Coconut source)
        , ["HEXPIRETIME", key, *_hashFieldArgs(fields)])  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexpiretime)  #169 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def hget(key: ByteString, field: ByteString) -> Returning[Maybe[bytes]]:  #182 (line in Coconut source)
    """
    hget :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe ByteString))
    -- get the value of a hash field
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["HGET", key, field])  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hget)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def hgetdel(key: ByteString, fields: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #190 (line in Coconut source)
    """
    hgetdel :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Maybe ByteString])
    -- returns the values associated with the specified fields in a hash and
    --  deletes those fields
    """  #195 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #196 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_5], ["HGETDEL", key, *_hashFieldArgs(fields)])  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hgetdel)  #190 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def hgetex(key: ByteString, fields: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #199 (line in Coconut source)
    """
    hgetex :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Maybe ByteString])
    -- returns the values associated with the specified fields in a hash and
    --  optionally updates the key expiration
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(hgetexOpts)(key, fields, defaultHGetExOpts)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hgetex)  #199 (line in Coconut source)


class HGetExOpts(_coconut.NamedTuple("HGetExOpts", [("hGetExSeconds", 'Maybe[int]'), ("hGetExMilliseconds", 'Maybe[int]'), ("hGetExUnixSeconds", 'Maybe[int]'), ("hGetExUnixMilliseconds", 'Maybe[int]'), ("hGetExPersist", 'bool')])):  #208 (line in Coconut source)
    """
    data HGetExOpts = HGetExOpts {..}
    """  #217 (line in Coconut source)


    #: defaultHGetExOpts :: HGetExOpts
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('hGetExSeconds', 'hGetExMilliseconds', 'hGetExUnixSeconds', 'hGetExUnixMilliseconds', 'hGetExPersist')  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        hGetExSeconds: Maybe[int]  #208 (line in Coconut source)
        hGetExMilliseconds: Maybe[int]  #208 (line in Coconut source)
        hGetExUnixSeconds: Maybe[int]  #208 (line in Coconut source)
        hGetExUnixMilliseconds: Maybe[int]  #208 (line in Coconut source)
        hGetExPersist: bool  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hGetExSeconds, hGetExMilliseconds, hGetExUnixSeconds, hGetExUnixMilliseconds, hGetExPersist,) = _coconut.data_field_getters(5)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
    def __new__(cls,  #208 (line in Coconut source)
        hGetExSeconds: Maybe[int]=nothing,  #209 (line in Coconut source)
        hGetExMilliseconds: Maybe[int]=nothing,  #210 (line in Coconut source)
        hGetExUnixSeconds: Maybe[int]=nothing,  #211 (line in Coconut source)
        hGetExUnixMilliseconds: Maybe[int]=nothing,  #212 (line in Coconut source)
        hGetExPersist: bool=False):  #213 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (hGetExSeconds, hGetExMilliseconds, hGetExUnixSeconds, hGetExUnixMilliseconds, hGetExPersist))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #208 (line in Coconut source)
        _field_defaults = {"hGetExSeconds": __new__.__defaults__[0], "hGetExMilliseconds": __new__.__defaults__[1], "hGetExUnixSeconds": __new__.__defaults__[2], "hGetExUnixMilliseconds": __new__.__defaults__[3], "hGetExPersist": __new__.__defaults__[4]}  #208 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hGetExSeconds', 'hGetExMilliseconds', 'hGetExUnixSeconds', 'hGetExUnixMilliseconds', 'hGetExPersist'))  #208 (line in Coconut source)

defaultHGetExOpts: HGetExOpts = HGetExOpts()  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #221 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def hgetexOpts(  #224 (line in Coconut source)
    key: ByteString,  #225 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString],  #226 (line in Coconut source)
    opts: HGetExOpts  #227 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #228 (line in Coconut source)
    """
    hgetexOpts :: RedisCtx m f => ByteString -> NonEmpty ByteString -> HGetExOpts -> m (f [Maybe ByteString])
    -- returns the values associated with the specified fields in a hash and
    --  optionally updates the key expiration
    """  #233 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #234 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_6], [  #234 (line in Coconut source)
            "HGETEX",  #237 (line in Coconut source)
            key,  #238 (line in Coconut source)
            *option(opts.hGetExSeconds, "EX"),  #239 (line in Coconut source)
            *option(opts.hGetExMilliseconds, "PX"),  #240 (line in Coconut source)
            *option(opts.hGetExUnixSeconds, "EXAT"),  #241 (line in Coconut source)
            *option(opts.hGetExUnixMilliseconds, "PXAT"),  #242 (line in Coconut source)
            *flag(opts.hGetExPersist, "PERSIST"),  #243 (line in Coconut source)
            *_hashFieldArgs(fields)])  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hgetexOpts)  #224 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def hgetall(key: ByteString) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]]:  #249 (line in Coconut source)
    """
    hgetall :: RedisCtx m f => ByteString -> m (f [(ByteString, ByteString)])
    -- get all the fields and values in a hash
    """  #253 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]  #254 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, bytes])]', _coconut_type_expr_7], ["HGETALL", key])  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hgetall)  #249 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def hincrby(key: ByteString, field: ByteString, increment: int) -> Returning[int]:  #257 (line in Coconut source)
    """
    hincrby :: RedisCtx m f => ByteString -> ByteString -> Int64 -> m (f Int64)
    -- increment the integer value of a hash field by the given number
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["HINCRBY", key, field, increment])  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hincrby)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def hincrbyfloat(  #265 (line in Coconut source)
    key: ByteString,  #266 (line in Coconut source)
    field: ByteString,  #267 (line in Coconut source)
    increment: float  #268 (line in Coconut source)
    ) -> Returning[float]:  #269 (line in Coconut source)
    """
    hincrbyfloat :: RedisCtx m f => ByteString -> ByteString -> Double -> m (f Double)
    -- increment the float value of a hash field by the given amount
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(float, ["HINCRBYFLOAT", key, field, increment])  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hincrbyfloat)  #265 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def hkeys(key: ByteString) -> Returning[_coconut.typing.Sequence[bytes]]:  #277 (line in Coconut source)
    """
    hkeys :: RedisCtx m f => ByteString -> m (f [ByteString])
    -- where N is size of the hash
    """  #281 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #282 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_8], ["HKEYS", key])  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hkeys)  #277 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def hlen(key: ByteString) -> Returning[int]:  #285 (line in Coconut source)
    """
    hlen :: RedisCtx m f => ByteString -> m (f Integer)
    -- get the number of fields in a hash
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["HLEN", key])  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hlen)  #285 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def hmget(key: ByteString, fields: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #293 (line in Coconut source)
    """
    hmget :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Maybe ByteString])
    -- get the values of all the given hash fields
    """  #297 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #298 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_9], ["HMGET", key, *fields])  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmget)  #293 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def hmset(  #301 (line in Coconut source)
    key: ByteString,  #302 (line in Coconut source)
    fieldValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #303 (line in Coconut source)
    ) -> Returning[Status]:  #304 (line in Coconut source)
    """
    hmset :: RedisCtx m f => ByteString -> NonEmpty (ByteString, ByteString) -> m (f Status)
    -- set multiple hash fields to multiple values
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["HMSET", key, *flatten(fieldValues)])  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmset)  #301 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def hrandfield(key: ByteString) -> Returning[Maybe[bytes]]:  #312 (line in Coconut source)
    """
    hrandfield :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- returns a random field from a hash
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["HRANDFIELD", key])  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hrandfield)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def hrandfieldCount(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #320 (line in Coconut source)
    """
    hrandfieldCount :: RedisCtx m f => ByteString -> Integer -> m (f [ByteString])
    -- returns one or more random fields from a hash
    """  #324 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #325 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_10], ["HRANDFIELD", key, count])  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hrandfieldCount)  #320 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def hrandfieldCountWithValues(  #328 (line in Coconut source)
    key: ByteString,  #329 (line in Coconut source)
    count: int  #330 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]]:  #331 (line in Coconut source)
    """
    hrandfieldCountWithValues :: RedisCtx m f => ByteString -> Integer -> m (f [(ByteString, ByteString)])
    -- returns one or more random fields and their values from a hash
    """  #335 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]  #336 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, bytes])]', _coconut_type_expr_11], ["HRANDFIELD", key, count, "WITHVALUES"])  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hrandfieldCountWithValues)  #328 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def hscan(key: ByteString, cursor: Cursor) -> Returning[(_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]])]:  #339 (line in Coconut source)
    """
    hscan :: RedisCtx m f => ByteString -> Cursor -> m (f (Cursor, [(ByteString, ByteString)]))
    -- incrementally iterate hash fields and associated values
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(hscanOpts)(key, cursor, defaultScanOpts)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hscan)  #339 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def hscanOpts(  #347 (line in Coconut source)
    key: ByteString,  #348 (line in Coconut source)
    cursor: Cursor,  #349 (line in Coconut source)
    opts: ScanOpts  #350 (line in Coconut source)
    ) -> Returning[(_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]])]:  #351 (line in Coconut source)
    """
    hscanOpts :: RedisCtx m f => ByteString -> Cursor -> ScanOpts -> m (f (Cursor, [(ByteString,
        ByteString)]))
    -- incrementally iterate hash fields and associated values
    """  #356 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and (  #357 (line in Coconut source)
        _coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]])  #358 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['(_coconut.tuple[Cursor, _coconut.typing.Sequence[(_coconut.tuple[bytes, bytes])]])', _coconut_type_expr_12]  #357 (line in Coconut source)
        , _addScanOpts(["HSCAN", key, cursor], opts))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hscanOpts)  #347 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def hpexpire(  #362 (line in Coconut source)
    key: ByteString,  #363 (line in Coconut source)
    milliseconds: int,  #364 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString]  #365 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationStatus]]:  #366 (line in Coconut source)
    """
    hpexpire :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> m (f
        [HashFieldExpirationStatus])
    -- sets expiration for hash fields using relative time to expire in
    --  milliseconds
    """  #372 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationStatus]  #373 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationStatus]', _coconut_type_expr_13],  #373 (line in Coconut source)
        ["HPEXPIRE", key, milliseconds, *_hashFieldArgs(fields)])  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hpexpire)  #362 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def hpexpireOpts(  #379 (line in Coconut source)
    key: ByteString,  #380 (line in Coconut source)
    milliseconds: int,  #381 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString],  #382 (line in Coconut source)
    opts: ExpireOpts  #383 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationStatus]]:  #384 (line in Coconut source)
    """
    hpexpireOpts :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> ExpireOpts -> m
        (f [HashFieldExpirationStatus])
    -- sets expiration for hash fields using relative time to expire in
    --  milliseconds
    """  #390 (line in Coconut source)
    _coconut_type_expr_14 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationStatus]  #391 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationStatus]', _coconut_type_expr_14], [  #391 (line in Coconut source)
            "HPEXPIRE",  #394 (line in Coconut source)
            key,  #395 (line in Coconut source)
            milliseconds,  #396 (line in Coconut source)
            *_hashFieldExpirationOptsToArgs(opts),  #397 (line in Coconut source)
            *_hashFieldArgs(fields)])  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hpexpireOpts)  #379 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def hpexpireat(  #403 (line in Coconut source)
    key: ByteString,  #404 (line in Coconut source)
    unixTimeMilliseconds: int,  #405 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString]  #406 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationStatus]]:  #407 (line in Coconut source)
    """
    hpexpireat :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> m (f
        [HashFieldExpirationStatus])
    -- sets expiration for hash fields using an absolute Unix timestamp in
    --  milliseconds
    """  #413 (line in Coconut source)
    _coconut_type_expr_15 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationStatus]  #414 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationStatus]', _coconut_type_expr_15],  #414 (line in Coconut source)
        ["HPEXPIREAT", key, unixTimeMilliseconds, *_hashFieldArgs(fields)])  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hpexpireat)  #403 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def hpexpireatOpts(  #420 (line in Coconut source)
    key: ByteString,  #421 (line in Coconut source)
    unixTimeMilliseconds: int,  #422 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString],  #423 (line in Coconut source)
    opts: ExpireOpts  #424 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationStatus]]:  #425 (line in Coconut source)
    """
    hpexpireatOpts :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> ExpireOpts ->
        m (f [HashFieldExpirationStatus])
    -- sets expiration for hash fields using an absolute Unix timestamp in
    --  milliseconds
    """  #431 (line in Coconut source)
    _coconut_type_expr_16 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationStatus]  #432 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationStatus]', _coconut_type_expr_16], [  #432 (line in Coconut source)
            "HPEXPIREAT",  #435 (line in Coconut source)
            key,  #436 (line in Coconut source)
            unixTimeMilliseconds,  #437 (line in Coconut source)
            *_hashFieldExpirationOptsToArgs(opts),  #438 (line in Coconut source)
            *_hashFieldArgs(fields)])  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hpexpireatOpts)  #420 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def hpexpiretime(  #444 (line in Coconut source)
    key: ByteString,  #445 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString]  #446 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationInfo]]:  #447 (line in Coconut source)
    """
    hpexpiretime :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [HashFieldExpirationInfo])
    -- returns the expiration time of hash fields as a Unix timestamp in
    --  milliseconds
    """  #452 (line in Coconut source)
    _coconut_type_expr_17 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationInfo]  #453 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationInfo]', _coconut_type_expr_17]  #453 (line in Coconut source)
        , ["HPEXPIRETIME", key, *_hashFieldArgs(fields)])  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hpexpiretime)  #444 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def hpttl(  #458 (line in Coconut source)
    key: ByteString,  #459 (line in Coconut source)
    fields: _coconut.typing.Sequence[ByteString]  #460 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[HashFieldExpirationInfo]]:  #461 (line in Coconut source)
    """
    hpttl :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [HashFieldExpirationInfo])
    -- returns the TTL in milliseconds of hash fields
    """  #465 (line in Coconut source)
    _coconut_type_expr_18 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationInfo]  #466 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationInfo]', _coconut_type_expr_18], ["HPTTL", key, *_hashFieldArgs(fields)])  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hpttl)  #458 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def hset(key: ByteString, fieldValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]) -> Returning[int]:  #469 (line in Coconut source)
    """
    hset :: RedisCtx m f => ByteString -> NonEmpty (ByteString, ByteString) -> m (f Integer)
    -- set the values of fields of a hash, resulting in how many are new
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["HSET", key, *flatten(fieldValues)])  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hset)  #469 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def hsetex(key: ByteString, fieldValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]) -> Returning[bool]:  #477 (line in Coconut source)
    """
    hsetex :: RedisCtx m f => ByteString -> NonEmpty (ByteString, ByteString) -> m (f Bool)
    -- sets fields in a hash and optionally updates the key expiration
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(hsetexOpts)(key, fieldValues, defaultHSetExOpts)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsetex)  #477 (line in Coconut source)


class _coconut_union_HSetExCondition(_coconut.union_base):  #485 (line in Coconut source)
    """
    data HSetExCondition = HSetExFnx | HSetExFxx
    """  #488 (line in Coconut source)
    __slots__ = ()  #485 (line in Coconut source)
    if TYPE_CHECKING:  #485 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HSetExFnx], _coconut.typing.Type[HSetExFxx]], ...]]'  #485 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HSetExCondition]]'  #485 (line in Coconut source)
    else:  #485 (line in Coconut source)
        _coconut_union_variants = ('HSetExFnx', 'HSetExFxx')  #485 (line in Coconut source)

    if TYPE_CHECKING:  #493 (line in Coconut source)
        def __encode__(self: HSetExCondition) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #493 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #493 (line in Coconut source)
                if _coconut.isinstance(self, HSetExFnx) or _coconut.isinstance(self, HSetExFxx):  #493 (line in Coconut source)
                    pass  #493 (line in Coconut source)
                else:  #493 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #493 (line in Coconut source)
            if _coconut.isinstance(self, HSetExFnx):  #495 (line in Coconut source)
                return b"FNX"  #495 (line in Coconut source)
            if _coconut.isinstance(self, HSetExFxx):  #496 (line in Coconut source)
                return b"FXX"  #496 (line in Coconut source)


            raise _coconut.NotImplementedError  #493 (line in Coconut source)
    else:  #493 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #493 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #493 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #493 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #493 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #493 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #493 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #493 (line in Coconut source)
            if not _coconut_match_check_1:  #495 (line in Coconut source)
                if _coconut_match_args_len == 1:  #495 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #495 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, HSetExFnx):  #495 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is HSetExFnx and _coconut.len(_coconut_match_temp_1) == 0 else _coconut_match_data_fields(_coconut_match_temp_1, HSetExFnx, 'HSetExFnx', 0)  #495 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #495 (line in Coconut source)
                            if not _coconut_match_kwargs:  #495 (line in Coconut source)
                                _coconut_match_check_1 = True  #495 (line in Coconut source)
                if _coconut_match_check_1:  #495 (line in Coconut source)

                    return b"FNX"  #495 (line in Coconut source)

            if not _coconut_match_check_1:  #496 (line in Coconut source)
                if _coconut_match_args_len == 1:  #496 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #496 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, HSetExFxx):  #496 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is HSetExFxx and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, HSetExFxx, 'HSetExFxx', 0)  #496 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #496 (line in Coconut source)
                            if not _coconut_match_kwargs:  #496 (line in Coconut source)
                                _coconut_match_check_1 = True  #496 (line in Coconut source)
                if _coconut_match_check_1:  #496 (line in Coconut source)

                    return b"FXX"  #496 (line in Coconut source)



            if _coconut_match_check_1 is False:  #493 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #493 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #485 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HSetExCondition = _coconut.class_named(_coconut_py_str('HSetExCondition'))(_coconut_union_HSetExCondition)  #485 (line in Coconut source)
class HSetExFnx(_coconut_union_HSetExCondition, _coconut.collections.namedtuple("HSetExFnx", ()), _coconut.union_variant):  #489 (line in Coconut source)
    __slots__ = ()  #489 (line in Coconut source)
    _coconut_is_data = True  #489 (line in Coconut source)
    __match_args__ = ()  #489 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #489 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #489 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #489 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #489 (line in Coconut source)
    def __eq__(self, other):  #489 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #489 (line in Coconut source)
    def __hash__(self):  #489 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #489 (line in Coconut source)
    if not TYPE_CHECKING:  #489 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #489 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #489 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #489 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #489 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #489 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #489 (line in Coconut source)

class HSetExFxx(_coconut_union_HSetExCondition, _coconut.collections.namedtuple("HSetExFxx", ()), _coconut.union_variant):  #490 (line in Coconut source)
    __slots__ = ()  #490 (line in Coconut source)
    _coconut_is_data = True  #490 (line in Coconut source)
    __match_args__ = ()  #490 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #490 (line in Coconut source)
    def __eq__(self, other):  #490 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #490 (line in Coconut source)
    def __hash__(self):  #490 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #490 (line in Coconut source)
    if not TYPE_CHECKING:  #490 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #490 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #490 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #490 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #490 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #490 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #490 (line in Coconut source)


if TYPE_CHECKING:  #485 (line in Coconut source)
    HSetExCondition = HSetExFnx | HSetExFxx  #485 (line in Coconut source)
else:  #485 (line in Coconut source)
    _coconut_union_HSetExCondition.__union_variants__ = (HSetExFnx, HSetExFxx)  #485 (line in Coconut source)
    _coconut_union_HSetExCondition.__union__ = _coconut_union_HSetExCondition  #485 (line in Coconut source)
    HSetExCondition = _coconut_union_HSetExCondition  #485 (line in Coconut source)

class HSetExOpts(_coconut.NamedTuple("HSetExOpts", [("hSetExSeconds", 'Maybe[int]'), ("hSetExMilliseconds", 'Maybe[int]'), ("hSetExUnixSeconds", 'Maybe[int]'), ("hSetExUnixMilliseconds", 'Maybe[int]'), ("hSetExCondition", 'Maybe[HSetExCondition]'), ("hSetExKeepTTL", 'bool')])):  #499 (line in Coconut source)
    """
    data HSetExOpts = HSetExOpts {..}
    """  #509 (line in Coconut source)


    #: defaultHSetExOpts :: HSetExOpts
    __slots__ = ()  #499 (line in Coconut source)
    _coconut_is_data = True  #499 (line in Coconut source)
    __match_args__ = ('hSetExSeconds', 'hSetExMilliseconds', 'hSetExUnixSeconds', 'hSetExUnixMilliseconds', 'hSetExCondition', 'hSetExKeepTTL')  #499 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #499 (line in Coconut source)
    def __eq__(self, other):  #499 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #499 (line in Coconut source)
    def __hash__(self):  #499 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #499 (line in Coconut source)
    if not TYPE_CHECKING:  #499 (line in Coconut source)
        hSetExSeconds: Maybe[int]  #499 (line in Coconut source)
        hSetExMilliseconds: Maybe[int]  #499 (line in Coconut source)
        hSetExUnixSeconds: Maybe[int]  #499 (line in Coconut source)
        hSetExUnixMilliseconds: Maybe[int]  #499 (line in Coconut source)
        hSetExCondition: Maybe[HSetExCondition]  #499 (line in Coconut source)
        hSetExKeepTTL: bool  #499 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #499 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #499 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #499 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #499 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #499 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hSetExSeconds, hSetExMilliseconds, hSetExUnixSeconds, hSetExUnixMilliseconds, hSetExCondition, hSetExKeepTTL,) = _coconut.data_field_getters(6)  #499 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #499 (line in Coconut source)
    def __new__(cls,  #499 (line in Coconut source)
        hSetExSeconds: Maybe[int]=nothing,  #500 (line in Coconut source)
        hSetExMilliseconds: Maybe[int]=nothing,  #501 (line in Coconut source)
        hSetExUnixSeconds: Maybe[int]=nothing,  #502 (line in Coconut source)
        hSetExUnixMilliseconds: Maybe[int]=nothing,  #503 (line in Coconut source)
        hSetExCondition: Maybe[HSetExCondition]=nothing,  #504 (line in Coconut source)
        hSetExKeepTTL: bool=False):  #505 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (hSetExSeconds, hSetExMilliseconds, hSetExUnixSeconds, hSetExUnixMilliseconds, hSetExCondition, hSetExKeepTTL))  #499 (line in Coconut source)
    if not TYPE_CHECKING:  #499 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #499 (line in Coconut source)
        _field_defaults = {"hSetExSeconds": __new__.__defaults__[0], "hSetExMilliseconds": __new__.__defaults__[1], "hSetExUnixSeconds": __new__.__defaults__[2], "hSetExUnixMilliseconds": __new__.__defaults__[3], "hSetExCondition": __new__.__defaults__[4], "hSetExKeepTTL": __new__.__defaults__[5]}  #499 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hSetExSeconds', 'hSetExMilliseconds', 'hSetExUnixSeconds', 'hSetExUnixMilliseconds', 'hSetExCondition', 'hSetExKeepTTL'))  #499 (line in Coconut source)

defaultHSetExOpts: HSetExOpts = HSetExOpts()  #513 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #513 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def hsetexOpts(  #516 (line in Coconut source)
    key: ByteString,  #517 (line in Coconut source)
    fieldValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])],  #518 (line in Coconut source)
    opts: HSetExOpts  #519 (line in Coconut source)
    ) -> Returning[bool]:  #520 (line in Coconut source)
    """
    hsetexOpts :: RedisCtx m f => ByteString -> NonEmpty (ByteString, ByteString) -> HSetExOpts -> m (f Bool)
    -- sets fields in a hash and optionally updates the key expiration
    """  #524 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #525 (line in Coconut source)
        bool, [  #526 (line in Coconut source)
            "HSETEX",  #528 (line in Coconut source)
            key,  #529 (line in Coconut source)
            *option(opts.hSetExCondition),  #530 (line in Coconut source)
            *option(opts.hSetExSeconds, "EX"),  #531 (line in Coconut source)
            *option(opts.hSetExMilliseconds, "PX"),  #532 (line in Coconut source)
            *option(opts.hSetExUnixSeconds, "EXAT"),  #533 (line in Coconut source)
            *option(opts.hSetExUnixMilliseconds, "PXAT"),  #534 (line in Coconut source)
            *flag(opts.hSetExKeepTTL, "KEEPTTL"),  #535 (line in Coconut source)
            "FIELDS",  #536 (line in Coconut source)
            len(fieldValues),  #537 (line in Coconut source)
            *flatten(fieldValues)])  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsetexOpts)  #516 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def hsetnx(key: ByteString, field: ByteString, value: ByteString) -> Returning[bool]:  #543 (line in Coconut source)
    """
    hsetnx :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Bool)
    -- set the value of a hash field, only if the field does not exist
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["HSETNX", key, field, value])  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsetnx)  #543 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def hstrlen(key: ByteString, field: ByteString) -> Returning[int]:  #551 (line in Coconut source)
    """
    hstrlen :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- get the length of the value of a hash field
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["HSTRLEN", key, field])  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hstrlen)  #551 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def httl(key: ByteString, fields: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[HashFieldExpirationInfo]]:  #559 (line in Coconut source)
    """
    httl :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [HashFieldExpirationInfo])
    -- returns the TTL in seconds of hash fields
    """  #563 (line in Coconut source)
    _coconut_type_expr_19 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[HashFieldExpirationInfo]  #564 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[HashFieldExpirationInfo]', _coconut_type_expr_19], ["HTTL", key, *_hashFieldArgs(fields)])  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httl)  #559 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def hvals(key: ByteString) -> Returning[_coconut.typing.Sequence[bytes]]:  #567 (line in Coconut source)
    """
    hvals :: RedisCtx m f => ByteString -> m (f [ByteString])
    -- get all the values in a hash
    """  #571 (line in Coconut source)
    _coconut_type_expr_20 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #572 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_20], ["HVALS", key])  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hvals)  #567 (line in Coconut source)


__all__ = [  #575 (line in Coconut source)
    "hdel",  #576 (line in Coconut source)
    "HashFieldExpirationStatus",  #577 (line in Coconut source)
    "HashFieldExpirationNoSuchField",  #578 (line in Coconut source)
    "HashFieldExpirationConditionNotMet",  #579 (line in Coconut source)
    "HashFieldExpirationSet",  #580 (line in Coconut source)
    "HashFieldExpirationDeleted",  #581 (line in Coconut source)
    "HashFieldExpirationInfo",  #582 (line in Coconut source)
    "HashFieldExpirationInfoNoSuchField",  #583 (line in Coconut source)
    "HashFieldExpirationInfoNoExpiration",  #584 (line in Coconut source)
    "HashFieldExpirationInfoAt",  #585 (line in Coconut source)
    "hexists",  #586 (line in Coconut source)
    "hexpire",  #587 (line in Coconut source)
    "hexpireOpts",  #588 (line in Coconut source)
    "hexpireat",  #589 (line in Coconut source)
    "hexpireatOpts",  #590 (line in Coconut source)
    "hexpiretime",  #591 (line in Coconut source)
    "hget",  #592 (line in Coconut source)
    "hgetdel",  #593 (line in Coconut source)
    "hgetex",  #594 (line in Coconut source)
    "HGetExOpts",  #595 (line in Coconut source)
    "defaultHGetExOpts",  #596 (line in Coconut source)
    "hgetexOpts",  #597 (line in Coconut source)
    "hgetall",  #598 (line in Coconut source)
    "hincrby",  #599 (line in Coconut source)
    "hincrbyfloat",  #600 (line in Coconut source)
    "hkeys",  #601 (line in Coconut source)
    "hlen",  #602 (line in Coconut source)
    "hmget",  #603 (line in Coconut source)
    "hmset",  #604 (line in Coconut source)
    "hrandfield",  #605 (line in Coconut source)
    "hrandfieldCount",  #606 (line in Coconut source)
    "hrandfieldCountWithValues",  #607 (line in Coconut source)
    "hscan",  #608 (line in Coconut source)
    "hscanOpts",  #609 (line in Coconut source)
    "hpexpire",  #610 (line in Coconut source)
    "hpexpireOpts",  #611 (line in Coconut source)
    "hpexpireat",  #612 (line in Coconut source)
    "hpexpireatOpts",  #613 (line in Coconut source)
    "hpexpiretime",  #614 (line in Coconut source)
    "hpttl",  #615 (line in Coconut source)
    "hset",  #616 (line in Coconut source)
    "hsetex",  #617 (line in Coconut source)
    "HSetExCondition",  #618 (line in Coconut source)
    "HSetExFnx",  #619 (line in Coconut source)
    "HSetExFxx",  #620 (line in Coconut source)
    "HSetExOpts",  #621 (line in Coconut source)
    "defaultHSetExOpts",  #622 (line in Coconut source)
    "hsetexOpts",  #623 (line in Coconut source)
    "hsetnx",  #624 (line in Coconut source)
    "hstrlen",  #625 (line in Coconut source)
    "httl",  #626 (line in Coconut source)
    "hvals"]  #627 (line in Coconut source)
