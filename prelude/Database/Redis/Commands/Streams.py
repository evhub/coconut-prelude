#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x74a9cd3b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Streams.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Streams: logs of records, which groups of consumers can
read.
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

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #9 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #9 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #10 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #11 (line in Coconut source)
from prelude.Database.Redis.Types import enumerated  #11 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #11 (line in Coconut source)
from prelude.Database.Redis.Types import option  #11 (line in Coconut source)
from prelude.Database.Redis.Types import record  #11 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #11 (line in Coconut source)


class XReadOpts(_coconut.NamedTuple("XReadOpts", [("block", 'Maybe[int]'), ("recordCount", 'Maybe[int]')])):  #16 (line in Coconut source)
    """
    data XReadOpts = XReadOpts {..}
    """  #19 (line in Coconut source)


    #: defaultXreadOpts :: XReadOpts
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('block', 'recordCount')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        block: Maybe[int]  #16 (line in Coconut source)
        recordCount: Maybe[int]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (block, recordCount,) = _coconut.data_field_getters(2)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    def __new__(cls, block: Maybe[int]=nothing, recordCount: Maybe[int]=nothing):  #16 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (block, recordCount))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #16 (line in Coconut source)
        _field_defaults = {"block": __new__.__defaults__[0], "recordCount": __new__.__defaults__[1]}  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('block', 'recordCount'))  #16 (line in Coconut source)

defaultXreadOpts: XReadOpts = XReadOpts()  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)


class XReadResponse(_coconut.NamedTuple("XReadResponse", [("stream", 'bytes'), ("records", '_coconut.typing.Sequence[StreamsRecord]')])):  #26 (line in Coconut source)
    """
    data XReadResponse = XReadResponse {..}
    """  #29 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('stream', 'records')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        stream: bytes  #26 (line in Coconut source)
        records: _coconut.typing.Sequence[StreamsRecord]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stream, records,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stream', 'records'))  #26 (line in Coconut source)

class StreamsRecord(_coconut.NamedTuple("StreamsRecord", [("recordId", 'bytes'), ("keyValues", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]')])):  #32 (line in Coconut source)
    """
    data StreamsRecord = StreamsRecord {..}
    """  #35 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('recordId', 'keyValues')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        recordId: bytes  #32 (line in Coconut source)
        keyValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (recordId, keyValues,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('recordId', 'keyValues'))  #32 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def xadd(  #38 (line in Coconut source)
    key: ByteString,  #39 (line in Coconut source)
    entryId: ByteString,  #40 (line in Coconut source)
    fieldValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #41 (line in Coconut source)
    ) -> Returning[bytes]:  #42 (line in Coconut source)
    """
    xadd :: RedisCtx m f => ByteString -> ByteString -> [(ByteString, ByteString)] -> m (f ByteString)
    -- adds a value to a stream
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(xaddOpts)(key, entryId, fieldValues, defaultXAddOpts)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xadd)  #38 (line in Coconut source)


def _internalTrimArgToList(opts: TrimOpts) -> T.List[T.Any]:  #50 (line in Coconut source)
    _coconut_case_match_to_0 = opts.trimOptsStrategy  #51 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #53 (line in Coconut source)
        _coconut_match_set_name_longest = _coconut_sentinel  #53 (line in Coconut source)
        _coconut_where_longest_0 = _coconut_sentinel  #53 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, TrimMaxlen):  #53 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, TrimMaxlen, 'TrimMaxlen', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #53 (line in Coconut source)
            _coconut_match_set_name_longest = _coconut_match_temp_0[0]  #53 (line in Coconut source)
            _coconut_case_match_check_0 = True  #53 (line in Coconut source)
    if _coconut_case_match_check_0:  #53 (line in Coconut source)
        _coconut_where_longest_0 = _coconut_match_set_name_longest  #53 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            try: assert _coconut.isinstance(opts.trimOptsStrategy, TrimMaxlen)  #53 (line in Coconut source)
            finally: pass  #53 (line in Coconut source)
        _coconut_where_strategy_0, _coconut_where_threshold_0 = ("MAXLEN", _coconut_where_longest_0)  #53 (line in Coconut source)
    else:  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #54 (line in Coconut source)
            try: assert not _coconut.isinstance(opts.trimOptsStrategy, _coconut.unhandled_data_type(TrimMaxlen, 1)[0] or TrimMaxlen)  #54 (line in Coconut source)
            finally: pass  #54 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_where_first_0 = _coconut_sentinel  #54 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TrimMinId):  #54 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, TrimMinId, 'TrimMinId', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #54 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_1[0]  #54 (line in Coconut source)
                _coconut_case_match_check_0 = True  #54 (line in Coconut source)
        if _coconut_case_match_check_0:  #54 (line in Coconut source)
            _coconut_where_first_0 = _coconut_match_set_name_first  #54 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                try: assert _coconut.isinstance(opts.trimOptsStrategy, TrimMinId)  #54 (line in Coconut source)
                finally: pass  #54 (line in Coconut source)
            _coconut_where_strategy_0, _coconut_where_threshold_0 = ("MINID", _coconut_where_first_0)  #54 (line in Coconut source)
        else:  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(TrimMaxlen, 1)[0] or TrimMaxlen) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(TrimMinId, 1)[0] or TrimMinId):  #52 (line in Coconut source)
                    _coconut.match_already_handled()  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #52 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #52 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #52 (line in Coconut source)
                raise _coconut_MatchError('strategy, threshold = match opts.trimOptsStrategy:', _coconut_case_match_to_0)  #52 (line in Coconut source)

    _coconut_case_match_to_1 = opts.trimOptsType  #55 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #56 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TrimExact):  #56 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, TrimExact, 'TrimExact', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #56 (line in Coconut source)
            _coconut_case_match_check_1 = True  #56 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #56 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            try: assert _coconut.isinstance(opts.trimOptsType, TrimExact)  #56 (line in Coconut source)
            finally: pass  #56 (line in Coconut source)
        _coconut_where_approximately_0, _coconut_where_limit_0 = ("=", [])  #56 (line in Coconut source)
    else:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #57 (line in Coconut source)
            try: assert not _coconut.isinstance(opts.trimOptsType, _coconut.unhandled_data_type(TrimExact, 0)[0] or TrimExact)  #57 (line in Coconut source)
            finally: pass  #57 (line in Coconut source)
            _coconut_match_set_name_most = _coconut_sentinel  #57 (line in Coconut source)
            _coconut_where_most_0 = _coconut_sentinel  #57 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TrimApprox):  #57 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, TrimApprox, 'TrimApprox', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #57 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                _coconut_case_match_check_1 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_1:  #57 (line in Coconut source)
            _coconut_where_most_0 = _coconut_match_set_name_most  #57 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                try: assert _coconut.isinstance(opts.trimOptsType, TrimApprox)  #57 (line in Coconut source)
                finally: pass  #57 (line in Coconut source)
            _coconut_where_approximately_0, _coconut_where_limit_0 = ("~", option(_coconut_where_most_0, "LIMIT"))  #57 (line in Coconut source)


        else:  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(TrimExact, 0)[0] or TrimExact) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(TrimApprox, 1)[0] or TrimApprox):  #55 (line in Coconut source)
                    _coconut.match_already_handled()  #55 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #55 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #55 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #55 (line in Coconut source)
                raise _coconut_MatchError('approximately, limit = match opts.trimOptsType:', _coconut_case_match_to_1)  #55 (line in Coconut source)

    return [_coconut_where_strategy_0, _coconut_where_approximately_0, _coconut_where_threshold_0, *_coconut_where_limit_0]  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_internalTrimArgToList)  #50 (line in Coconut source)


class XAddOpts(_coconut.NamedTuple("XAddOpts", [("xAddTrimOpts", 'Maybe[TrimOpts]'), ("xAddnoMkStream", 'bool')])):  #60 (line in Coconut source)
    """
    data XAddOpts = XAddOpts {..}
    """  #63 (line in Coconut source)


    #: defaultXAddOpts :: XAddOpts
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('xAddTrimOpts', 'xAddnoMkStream')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        xAddTrimOpts: Maybe[TrimOpts]  #60 (line in Coconut source)
        xAddnoMkStream: bool  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xAddTrimOpts, xAddnoMkStream,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    def __new__(cls, xAddTrimOpts: Maybe[TrimOpts]=nothing, xAddnoMkStream: bool=False):  #60 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xAddTrimOpts, xAddnoMkStream))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #60 (line in Coconut source)
        _field_defaults = {"xAddTrimOpts": __new__.__defaults__[0], "xAddnoMkStream": __new__.__defaults__[1]}  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xAddTrimOpts', 'xAddnoMkStream'))  #60 (line in Coconut source)

defaultXAddOpts: XAddOpts = XAddOpts()  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def xaddOpts(  #70 (line in Coconut source)
    key: ByteString,  #71 (line in Coconut source)
    entryId: ByteString,  #72 (line in Coconut source)
    fieldValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])],  #73 (line in Coconut source)
    opts: XAddOpts  #74 (line in Coconut source)
    ) -> Returning[bytes]:  #75 (line in Coconut source)
    """
    xaddOpts :: RedisCtx m f => ByteString -> ByteString -> [(ByteString, ByteString)] -> XAddOpts
        -> m (f ByteString)
    -- add a value to a stream
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #81 (line in Coconut source)
        bytes, [  #82 (line in Coconut source)
            "XADD",  #84 (line in Coconut source)
            key,  #85 (line in Coconut source)
            *flag(opts.xAddnoMkStream, "NOMKSTREAM"),  #86 (line in Coconut source)
            *maybe([], _internalTrimArgToList, opts.xAddTrimOpts),  #87 (line in Coconut source)
            entryId,  #88 (line in Coconut source)
            *flatten(fieldValues)])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xaddOpts)  #70 (line in Coconut source)


class TrimOpts(_coconut.NamedTuple("TrimOpts", [("trimOptsStrategy", 'TrimStrategy'), ("trimOptsType", 'TrimType')])):  #94 (line in Coconut source)
    """
    data TrimOpts = TrimOpts {..}
    """  #97 (line in Coconut source)


    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('trimOptsStrategy', 'trimOptsType')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        trimOptsStrategy: TrimStrategy  #94 (line in Coconut source)
        trimOptsType: TrimType  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trimOptsStrategy, trimOptsType,) = _coconut.data_field_getters(2)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trimOptsStrategy', 'trimOptsType'))  #94 (line in Coconut source)

class _coconut_union_TrimStrategy(_coconut.union_base):  #100 (line in Coconut source)
    """
    data TrimStrategy = TrimMaxlen Integer | TrimMinId ByteString
    -- trimming strategy
    """  #104 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TrimMaxlen], _coconut.typing.Type[TrimMinId]], ...]]'  #100 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TrimStrategy]]'  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        _coconut_union_variants = ('TrimMaxlen', 'TrimMinId')  #100 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TrimStrategy = _coconut.class_named(_coconut_py_str('TrimStrategy'))(_coconut_union_TrimStrategy)  #100 (line in Coconut source)
class TrimMaxlen(_coconut_union_TrimStrategy, _coconut.NamedTuple("TrimMaxlen", [("length", 'int')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('length',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        length: int  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (length,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('length',))  #105 (line in Coconut source)
class TrimMinId(_coconut_union_TrimStrategy, _coconut.NamedTuple("TrimMinId", [("message", 'ByteString')]), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('message',)  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        message: ByteString  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #106 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    TrimStrategy = TrimMaxlen | TrimMinId  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _coconut_union_TrimStrategy.__union_variants__ = (TrimMaxlen, TrimMinId)  #100 (line in Coconut source)
    _coconut_union_TrimStrategy.__union__ = _coconut_union_TrimStrategy  #100 (line in Coconut source)
    TrimStrategy = _coconut_union_TrimStrategy  #100 (line in Coconut source)

class _coconut_union_TrimType(_coconut.union_base):  #109 (line in Coconut source)
    """
    data TrimType = TrimExact | TrimApprox (Maybe Integer)
    -- type of the trimming
    """  #113 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    if TYPE_CHECKING:  #109 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TrimExact], _coconut.typing.Type[TrimApprox]], ...]]'  #109 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TrimType]]'  #109 (line in Coconut source)
    else:  #109 (line in Coconut source)
        _coconut_union_variants = ('TrimExact', 'TrimApprox')  #109 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TrimType = _coconut.class_named(_coconut_py_str('TrimType'))(_coconut_union_TrimType)  #109 (line in Coconut source)
class TrimExact(_coconut_union_TrimType, _coconut.collections.namedtuple("TrimExact", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

class TrimApprox(_coconut_union_TrimType, _coconut.NamedTuple("TrimApprox", [("limit", 'Maybe[int]')]), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('limit',)  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        limit: Maybe[int]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #115 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    TrimType = TrimExact | TrimApprox  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    _coconut_union_TrimType.__union_variants__ = (TrimExact, TrimApprox)  #109 (line in Coconut source)
    _coconut_union_TrimType.__union__ = _coconut_union_TrimType  #109 (line in Coconut source)
    TrimType = _coconut_union_TrimType  #109 (line in Coconut source)

def trimOpts(strategy: TrimStrategy, trim_type: TrimType) -> TrimOpts:  #118 (line in Coconut source)
    """
    trimOpts :: TrimStrategy -> TrimType -> TrimOpts
    """  #121 (line in Coconut source)
    return TrimOpts(strategy, trim_type)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimOpts)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def xread(  #125 (line in Coconut source)
    streamsAndIds: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #126 (line in Coconut source)
    ) -> Returning[Maybe[_coconut.typing.Sequence[XReadResponse]]]:  #127 (line in Coconut source)
    """
    xread :: RedisCtx m f => [(ByteString, ByteString)] -> m (f (Maybe [XReadResponse]))
    -- read values from a stream
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(xreadOpts)(streamsAndIds, defaultXreadOpts)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xread)  #125 (line in Coconut source)


def _internalXreadArgs(  #135 (line in Coconut source)
    streamsAndIds: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])],  #136 (line in Coconut source)
    opts: XReadOpts  #137 (line in Coconut source)
    ) -> T.List[T.Any]:  #138 (line in Coconut source)
    return [  #139 (line in Coconut source)
        *option(opts.block, "BLOCK"),  #140 (line in Coconut source)
        *option(opts.recordCount, "COUNT"),  #141 (line in Coconut source)
        "STREAMS",  #142 (line in Coconut source)
        *[stream for stream, _ in streamsAndIds],  #143 (line in Coconut source)
        *[recordId for _, recordId in streamsAndIds]]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_internalXreadArgs)  #135 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def xreadOpts(  #148 (line in Coconut source)
    streamsAndIds: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])],  #149 (line in Coconut source)
    opts: XReadOpts  #150 (line in Coconut source)
    ) -> Returning[Maybe[_coconut.typing.Sequence[XReadResponse]]]:  #151 (line in Coconut source)
    """
    xreadOpts :: RedisCtx m f => [(ByteString, ByteString)] -> XReadOpts -> m (f (Maybe [XReadResponse]))
    -- read values from a stream
    """  #155 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[XReadResponse]]  #156 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[_coconut.typing.Sequence[XReadResponse]]', _coconut_type_expr_0]  #156 (line in Coconut source)
        , ["XREAD", *_internalXreadArgs(streamsAndIds, opts)])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xreadOpts)  #148 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def xreadGroup(  #161 (line in Coconut source)
    groupName: ByteString,  #162 (line in Coconut source)
    consumerName: ByteString,  #163 (line in Coconut source)
    streamsAndIds: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #164 (line in Coconut source)
    ) -> Returning[Maybe[_coconut.typing.Sequence[XReadResponse]]]:  #165 (line in Coconut source)
    """
    xreadGroup :: RedisCtx m f => ByteString -> ByteString -> [(ByteString, ByteString)] -> m (f
        (Maybe [XReadResponse]))
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(xreadGroupOpts)(groupName, consumerName, streamsAndIds, defaultXReadGroupOpts)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xreadGroup)  #161 (line in Coconut source)


class XReadGroupOpts(_coconut.NamedTuple("XReadGroupOpts", [("xReadGroupBlock", 'Maybe[int]'), ("xReadGroupCount", 'Maybe[int]'), ("xReadGroupNoAck", 'bool')])):  #173 (line in Coconut source)
    """
    data XReadGroupOpts = XReadGroupOpts {..}
    """  #180 (line in Coconut source)


    #: defaultXReadGroupOpts :: XReadGroupOpts
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('xReadGroupBlock', 'xReadGroupCount', 'xReadGroupNoAck')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        xReadGroupBlock: Maybe[int]  #173 (line in Coconut source)
        xReadGroupCount: Maybe[int]  #173 (line in Coconut source)
        xReadGroupNoAck: bool  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xReadGroupBlock, xReadGroupCount, xReadGroupNoAck,) = _coconut.data_field_getters(3)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    def __new__(cls,  #173 (line in Coconut source)
        xReadGroupBlock: Maybe[int]=nothing,  #174 (line in Coconut source)
        xReadGroupCount: Maybe[int]=nothing,  #175 (line in Coconut source)
        xReadGroupNoAck: bool=False):  #176 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xReadGroupBlock, xReadGroupCount, xReadGroupNoAck))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #173 (line in Coconut source)
        _field_defaults = {"xReadGroupBlock": __new__.__defaults__[0], "xReadGroupCount": __new__.__defaults__[1], "xReadGroupNoAck": __new__.__defaults__[2]}  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xReadGroupBlock', 'xReadGroupCount', 'xReadGroupNoAck'))  #173 (line in Coconut source)

defaultXReadGroupOpts: XReadGroupOpts = XReadGroupOpts()  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def xreadGroupOpts(  #187 (line in Coconut source)
    groupName: ByteString,  #188 (line in Coconut source)
    consumerName: ByteString,  #189 (line in Coconut source)
    streamsAndIds: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])],  #190 (line in Coconut source)
    opts: XReadGroupOpts  #191 (line in Coconut source)
    ) -> Returning[Maybe[_coconut.typing.Sequence[XReadResponse]]]:  #192 (line in Coconut source)
    """
    xreadGroupOpts :: RedisCtx m f => ByteString -> ByteString -> [(ByteString, ByteString)] ->
        XReadGroupOpts -> m (f (Maybe [XReadResponse]))
    """  #196 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[XReadResponse]]  #197 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[_coconut.typing.Sequence[XReadResponse]]', _coconut_type_expr_1], [  #197 (line in Coconut source)
            "XREADGROUP",  #200 (line in Coconut source)
            "GROUP",  #201 (line in Coconut source)
            groupName,  #202 (line in Coconut source)
            consumerName,  #203 (line in Coconut source)
            *option(opts.xReadGroupCount, "COUNT"),  #204 (line in Coconut source)
            *option(opts.xReadGroupBlock, "BLOCK"),  #205 (line in Coconut source)
            *flag(opts.xReadGroupNoAck, "NOACK"),  #206 (line in Coconut source)
            "STREAMS",  #207 (line in Coconut source)
            *[stream for stream, _ in streamsAndIds],  #208 (line in Coconut source)
            *[recordId for _, recordId in streamsAndIds]])  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xreadGroupOpts)  #187 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def xack(  #214 (line in Coconut source)
    stream: ByteString,  #215 (line in Coconut source)
    groupName: ByteString,  #216 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString]  #217 (line in Coconut source)
    ) -> Returning[int]:  #218 (line in Coconut source)
    """
    xack :: RedisCtx m f => ByteString -> ByteString -> [ByteString] -> m (f Integer)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["XACK", stream, groupName, *messageIds])  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xack)  #214 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def xackdel(  #225 (line in Coconut source)
    stream: ByteString,  #226 (line in Coconut source)
    groupName: ByteString,  #227 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString]  #228 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[XEntryDeletionResult]]:  #229 (line in Coconut source)
    """
    xackdel :: RedisCtx m f => ByteString -> ByteString -> NonEmpty ByteString -> m (f [XEntryDeletionResult])
    -- acknowledges and conditionally deletes entries for a consumer group
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(xackdelOpts)(stream, groupName, messageIds, defaultXEntryDeletionOpts)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xackdel)  #225 (line in Coconut source)


def _xEntryDeletionOptsToArgs(opts: XEntryDeletionOpts) -> T.List[T.Any]:  #237 (line in Coconut source)
    return [opts.xEntryDeletionRefPolicy,]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xEntryDeletionOptsToArgs)  #237 (line in Coconut source)


def _xEntryIdsBlockArgs(messageIds: _coconut.typing.Sequence[ByteString]) -> T.List[T.Any]:  #241 (line in Coconut source)
    return ["IDS", len(messageIds), *messageIds]  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xEntryIdsBlockArgs)  #241 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def xackdelOpts(  #245 (line in Coconut source)
    stream: ByteString,  #246 (line in Coconut source)
    groupName: ByteString,  #247 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString],  #248 (line in Coconut source)
    opts: XEntryDeletionOpts  #249 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[XEntryDeletionResult]]:  #250 (line in Coconut source)
    """
    xackdelOpts :: RedisCtx m f => ByteString -> ByteString -> NonEmpty ByteString ->
        XEntryDeletionOpts -> m (f [XEntryDeletionResult])
    -- acknowledges and conditionally deletes entries for a consumer group
    """  #255 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[XEntryDeletionResult]  #256 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[XEntryDeletionResult]', _coconut_type_expr_2], [  #256 (line in Coconut source)
            "XACKDEL",  #259 (line in Coconut source)
            stream,  #260 (line in Coconut source)
            groupName,  #261 (line in Coconut source)
            *_xEntryDeletionOptsToArgs(opts),  #262 (line in Coconut source)
            *_xEntryIdsBlockArgs(messageIds)])  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xackdelOpts)  #245 (line in Coconut source)


class _coconut_union_XRefPolicy(_coconut.union_base):  #268 (line in Coconut source)
    """
    data XRefPolicy = XRefPolicyKeepRef | XRefPolicyDelRef | XRefPolicyAcked
    """  #271 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    if TYPE_CHECKING:  #268 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XRefPolicyKeepRef], _coconut.typing.Type[XRefPolicyDelRef], _coconut.typing.Type[XRefPolicyAcked]], ...]]'  #268 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XRefPolicy]]'  #268 (line in Coconut source)
    else:  #268 (line in Coconut source)
        _coconut_union_variants = ('XRefPolicyKeepRef', 'XRefPolicyDelRef', 'XRefPolicyAcked')  #268 (line in Coconut source)

    if TYPE_CHECKING:  #277 (line in Coconut source)
        def __encode__(self: XRefPolicy) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #277 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #277 (line in Coconut source)
                if _coconut.isinstance(self, XRefPolicyKeepRef) or _coconut.isinstance(self, XRefPolicyDelRef) or _coconut.isinstance(self, XRefPolicyAcked):  #277 (line in Coconut source)
                    pass  #277 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #277 (line in Coconut source)
            if _coconut.isinstance(self, XRefPolicyKeepRef):  #279 (line in Coconut source)
                return b"KEEPREF"  #279 (line in Coconut source)
            if _coconut.isinstance(self, XRefPolicyDelRef):  #280 (line in Coconut source)
                return b"DELREF"  #280 (line in Coconut source)
            if _coconut.isinstance(self, XRefPolicyAcked):  #281 (line in Coconut source)
                return b"ACKED"  #281 (line in Coconut source)


            raise _coconut.NotImplementedError  #277 (line in Coconut source)
    else:  #277 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #277 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #277 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #277 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #277 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
            if not _coconut_match_check_0:  #279 (line in Coconut source)
                if _coconut_match_args_len == 1:  #279 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #279 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, XRefPolicyKeepRef):  #279 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is XRefPolicyKeepRef and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, XRefPolicyKeepRef, 'XRefPolicyKeepRef', 0)  #279 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #279 (line in Coconut source)
                            if not _coconut_match_kwargs:  #279 (line in Coconut source)
                                _coconut_match_check_0 = True  #279 (line in Coconut source)
                if _coconut_match_check_0:  #279 (line in Coconut source)

                    return b"KEEPREF"  #279 (line in Coconut source)

            if not _coconut_match_check_0:  #280 (line in Coconut source)
                if _coconut_match_args_len == 1:  #280 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #280 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, XRefPolicyDelRef):  #280 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is XRefPolicyDelRef and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, XRefPolicyDelRef, 'XRefPolicyDelRef', 0)  #280 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #280 (line in Coconut source)
                            if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                _coconut_match_check_0 = True  #280 (line in Coconut source)
                if _coconut_match_check_0:  #280 (line in Coconut source)

                    return b"DELREF"  #280 (line in Coconut source)

            if not _coconut_match_check_0:  #281 (line in Coconut source)
                if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, XRefPolicyAcked):  #281 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is XRefPolicyAcked and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, XRefPolicyAcked, 'XRefPolicyAcked', 0)  #281 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_0 = True  #281 (line in Coconut source)
                if _coconut_match_check_0:  #281 (line in Coconut source)

                    return b"ACKED"  #281 (line in Coconut source)



            if _coconut_match_check_0 is False:  #277 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #268 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_XRefPolicy = _coconut.class_named(_coconut_py_str('XRefPolicy'))(_coconut_union_XRefPolicy)  #268 (line in Coconut source)
class XRefPolicyKeepRef(_coconut_union_XRefPolicy, _coconut.collections.namedtuple("XRefPolicyKeepRef", ()), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ()  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)

class XRefPolicyDelRef(_coconut_union_XRefPolicy, _coconut.collections.namedtuple("XRefPolicyDelRef", ()), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ()  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)

class XRefPolicyAcked(_coconut_union_XRefPolicy, _coconut.collections.namedtuple("XRefPolicyAcked", ()), _coconut.union_variant):  #274 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ()  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    XRefPolicy = XRefPolicyKeepRef | XRefPolicyDelRef | XRefPolicyAcked  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    _coconut_union_XRefPolicy.__union_variants__ = (XRefPolicyKeepRef, XRefPolicyDelRef, XRefPolicyAcked)  #268 (line in Coconut source)
    _coconut_union_XRefPolicy.__union__ = _coconut_union_XRefPolicy  #268 (line in Coconut source)
    XRefPolicy = _coconut_union_XRefPolicy  #268 (line in Coconut source)

class XEntryDeletionOpts(_coconut.NamedTuple("XEntryDeletionOpts", [("xEntryDeletionRefPolicy", 'XRefPolicy')])):  #284 (line in Coconut source)
    """
    data XEntryDeletionOpts = XEntryDeletionOpts {..}
    """  #287 (line in Coconut source)


    #: defaultXEntryDeletionOpts :: XEntryDeletionOpts
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('xEntryDeletionRefPolicy',)  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        xEntryDeletionRefPolicy: XRefPolicy  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xEntryDeletionRefPolicy,) = _coconut.data_field_getters(1)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    def __new__(cls, xEntryDeletionRefPolicy: XRefPolicy=XRefPolicyKeepRef()):  #284 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xEntryDeletionRefPolicy,))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #284 (line in Coconut source)
        _field_defaults = {"xEntryDeletionRefPolicy": __new__.__defaults__[0]}  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xEntryDeletionRefPolicy',))  #284 (line in Coconut source)

defaultXEntryDeletionOpts: XEntryDeletionOpts = XEntryDeletionOpts()  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #291 (line in Coconut source)


class _coconut_union_XEntryDeletionResult(_coconut.union_base):  #294 (line in Coconut source)
    """
    data XEntryDeletionResult = XEntryDeletionResultNotFound |
        XEntryDeletionResultDeleted | XEntryDeletionResultNotDeleted
    """  #298 (line in Coconut source)
    __slots__ = ()  #294 (line in Coconut source)
    if TYPE_CHECKING:  #294 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XEntryDeletionResultNotFound], _coconut.typing.Type[XEntryDeletionResultDeleted], _coconut.typing.Type[XEntryDeletionResultNotDeleted]], ...]]'  #294 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XEntryDeletionResult]]'  #294 (line in Coconut source)
    else:  #294 (line in Coconut source)
        _coconut_union_variants = ('XEntryDeletionResultNotFound', 'XEntryDeletionResultDeleted', 'XEntryDeletionResultNotDeleted')  #294 (line in Coconut source)

    @staticmethod  #304 (line in Coconut source)
    @_coconut_tco  #305 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, XEntryDeletionResult]:  #305 (line in Coconut source)
        return _coconut_tail_call_of(enumerated)(_DELETION, r)  #306 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #294 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_XEntryDeletionResult = _coconut.class_named(_coconut_py_str('XEntryDeletionResult'))(_coconut_union_XEntryDeletionResult)  #294 (line in Coconut source)
class XEntryDeletionResultNotFound(_coconut_union_XEntryDeletionResult, _coconut.collections.namedtuple("XEntryDeletionResultNotFound", ()), _coconut.union_variant):  #299 (line in Coconut source)
    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ()  #299 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)

class XEntryDeletionResultDeleted(_coconut_union_XEntryDeletionResult, _coconut.collections.namedtuple("XEntryDeletionResultDeleted", ()), _coconut.union_variant):  #300 (line in Coconut source)
    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ()  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #300 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

class XEntryDeletionResultNotDeleted(_coconut_union_XEntryDeletionResult, _coconut.collections.namedtuple("XEntryDeletionResultNotDeleted", ()), _coconut.union_variant):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ()  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)


if TYPE_CHECKING:  #294 (line in Coconut source)
    XEntryDeletionResult = XEntryDeletionResultNotFound | XEntryDeletionResultDeleted | XEntryDeletionResultNotDeleted  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    _coconut_union_XEntryDeletionResult.__union_variants__ = (XEntryDeletionResultNotFound, XEntryDeletionResultDeleted, XEntryDeletionResultNotDeleted)  #294 (line in Coconut source)
    _coconut_union_XEntryDeletionResult.__union__ = _coconut_union_XEntryDeletionResult  #294 (line in Coconut source)
    XEntryDeletionResult = _coconut_union_XEntryDeletionResult  #294 (line in Coconut source)

_DELETION: dict[_coconut.typing.Union[int, bytes], XEntryDeletionResult] = {  #309 (line in Coconut source)
    -1: XEntryDeletionResultNotFound(),  #310 (line in Coconut source)
    1: XEntryDeletionResultDeleted(),  #311 (line in Coconut source)
    2: XEntryDeletionResultNotDeleted()}  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #309 (line in Coconut source)


class XCfgSetOpts(_coconut.NamedTuple("XCfgSetOpts", [("xCfgSetIdmpDuration", 'Maybe[int]'), ("xCfgSetIdmpMaxsize", 'Maybe[int]')])):  #316 (line in Coconut source)
    """
    data XCfgSetOpts = XCfgSetOpts {..}
    """  #322 (line in Coconut source)


    #: defaultXCfgSetOpts :: XCfgSetOpts
    __slots__ = ()  #316 (line in Coconut source)
    _coconut_is_data = True  #316 (line in Coconut source)
    __match_args__ = ('xCfgSetIdmpDuration', 'xCfgSetIdmpMaxsize')  #316 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #316 (line in Coconut source)
    def __eq__(self, other):  #316 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #316 (line in Coconut source)
    def __hash__(self):  #316 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #316 (line in Coconut source)
    if not TYPE_CHECKING:  #316 (line in Coconut source)
        xCfgSetIdmpDuration: Maybe[int]  #316 (line in Coconut source)
        xCfgSetIdmpMaxsize: Maybe[int]  #316 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #316 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #316 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #316 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #316 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #316 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xCfgSetIdmpDuration, xCfgSetIdmpMaxsize,) = _coconut.data_field_getters(2)  #316 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #316 (line in Coconut source)
    def __new__(cls,  #316 (line in Coconut source)
        xCfgSetIdmpDuration: Maybe[int]=nothing,  #317 (line in Coconut source)
        xCfgSetIdmpMaxsize: Maybe[int]=nothing):  #318 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xCfgSetIdmpDuration, xCfgSetIdmpMaxsize))  #316 (line in Coconut source)
    if not TYPE_CHECKING:  #316 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #316 (line in Coconut source)
        _field_defaults = {"xCfgSetIdmpDuration": __new__.__defaults__[0], "xCfgSetIdmpMaxsize": __new__.__defaults__[1]}  #316 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xCfgSetIdmpDuration', 'xCfgSetIdmpMaxsize'))  #316 (line in Coconut source)

defaultXCfgSetOpts: XCfgSetOpts = XCfgSetOpts()  #326 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #326 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def xcfgset(key: ByteString, opts: XCfgSetOpts) -> Returning[Status]:  #329 (line in Coconut source)
    """
    xcfgset :: RedisCtx m f => ByteString -> XCfgSetOpts -> m (f Status)
    -- sets the IDMP configuration parameters for a stream
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #334 (line in Coconut source)
        Status, [  #335 (line in Coconut source)
            "XCFGSET",  #337 (line in Coconut source)
            key,  #338 (line in Coconut source)
            *option(opts.xCfgSetIdmpDuration, "IDMP-DURATION"),  #339 (line in Coconut source)
            *option(opts.xCfgSetIdmpMaxsize, "IDMP-MAXSIZE")])  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xcfgset)  #329 (line in Coconut source)


class _coconut_union_XNackMode(_coconut.union_base):  #345 (line in Coconut source)
    """
    data XNackMode = XNackSilent | XNackFail | XNackFatal
    """  #348 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    if TYPE_CHECKING:  #345 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XNackSilent], _coconut.typing.Type[XNackFail], _coconut.typing.Type[XNackFatal]], ...]]'  #345 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XNackMode]]'  #345 (line in Coconut source)
    else:  #345 (line in Coconut source)
        _coconut_union_variants = ('XNackSilent', 'XNackFail', 'XNackFatal')  #345 (line in Coconut source)

    if TYPE_CHECKING:  #354 (line in Coconut source)
        def __encode__(self: XNackMode) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #354 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #354 (line in Coconut source)
                if _coconut.isinstance(self, XNackSilent) or _coconut.isinstance(self, XNackFail) or _coconut.isinstance(self, XNackFatal):  #354 (line in Coconut source)
                    pass  #354 (line in Coconut source)
                else:  #354 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #354 (line in Coconut source)
            if _coconut.isinstance(self, XNackSilent):  #356 (line in Coconut source)
                return b"SILENT"  #356 (line in Coconut source)
            if _coconut.isinstance(self, XNackFail):  #357 (line in Coconut source)
                return b"FAIL"  #357 (line in Coconut source)
            if _coconut.isinstance(self, XNackFatal):  #358 (line in Coconut source)
                return b"FATAL"  #358 (line in Coconut source)


            raise _coconut.NotImplementedError  #354 (line in Coconut source)
    else:  #354 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #354 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #354 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #354 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #354 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
            if not _coconut_match_check_1:  #356 (line in Coconut source)
                if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #356 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, XNackSilent):  #356 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is XNackSilent and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, XNackSilent, 'XNackSilent', 0)  #356 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #356 (line in Coconut source)
                            if not _coconut_match_kwargs:  #356 (line in Coconut source)
                                _coconut_match_check_1 = True  #356 (line in Coconut source)
                if _coconut_match_check_1:  #356 (line in Coconut source)

                    return b"SILENT"  #356 (line in Coconut source)

            if not _coconut_match_check_1:  #357 (line in Coconut source)
                if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #357 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, XNackFail):  #357 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is XNackFail and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, XNackFail, 'XNackFail', 0)  #357 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #357 (line in Coconut source)
                            if not _coconut_match_kwargs:  #357 (line in Coconut source)
                                _coconut_match_check_1 = True  #357 (line in Coconut source)
                if _coconut_match_check_1:  #357 (line in Coconut source)

                    return b"FAIL"  #357 (line in Coconut source)

            if not _coconut_match_check_1:  #358 (line in Coconut source)
                if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #358 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, XNackFatal):  #358 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is XNackFatal and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, XNackFatal, 'XNackFatal', 0)  #358 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #358 (line in Coconut source)
                            if not _coconut_match_kwargs:  #358 (line in Coconut source)
                                _coconut_match_check_1 = True  #358 (line in Coconut source)
                if _coconut_match_check_1:  #358 (line in Coconut source)

                    return b"FATAL"  #358 (line in Coconut source)



            if _coconut_match_check_1 is False:  #354 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #345 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_XNackMode = _coconut.class_named(_coconut_py_str('XNackMode'))(_coconut_union_XNackMode)  #345 (line in Coconut source)
class XNackSilent(_coconut_union_XNackMode, _coconut.collections.namedtuple("XNackSilent", ()), _coconut.union_variant):  #349 (line in Coconut source)
    __slots__ = ()  #349 (line in Coconut source)
    _coconut_is_data = True  #349 (line in Coconut source)
    __match_args__ = ()  #349 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #349 (line in Coconut source)
    def __eq__(self, other):  #349 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #349 (line in Coconut source)
    def __hash__(self):  #349 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #349 (line in Coconut source)
    if not TYPE_CHECKING:  #349 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #349 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #349 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #349 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #349 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #349 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #349 (line in Coconut source)

class XNackFail(_coconut_union_XNackMode, _coconut.collections.namedtuple("XNackFail", ()), _coconut.union_variant):  #350 (line in Coconut source)
    __slots__ = ()  #350 (line in Coconut source)
    _coconut_is_data = True  #350 (line in Coconut source)
    __match_args__ = ()  #350 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #350 (line in Coconut source)
    def __eq__(self, other):  #350 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #350 (line in Coconut source)
    def __hash__(self):  #350 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #350 (line in Coconut source)
    if not TYPE_CHECKING:  #350 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #350 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #350 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #350 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #350 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #350 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #350 (line in Coconut source)

class XNackFatal(_coconut_union_XNackMode, _coconut.collections.namedtuple("XNackFatal", ()), _coconut.union_variant):  #351 (line in Coconut source)
    __slots__ = ()  #351 (line in Coconut source)
    _coconut_is_data = True  #351 (line in Coconut source)
    __match_args__ = ()  #351 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #351 (line in Coconut source)
    def __eq__(self, other):  #351 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #351 (line in Coconut source)
    def __hash__(self):  #351 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #351 (line in Coconut source)
    if not TYPE_CHECKING:  #351 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #351 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #351 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #351 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #351 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #351 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #351 (line in Coconut source)


if TYPE_CHECKING:  #345 (line in Coconut source)
    XNackMode = XNackSilent | XNackFail | XNackFatal  #345 (line in Coconut source)
else:  #345 (line in Coconut source)
    _coconut_union_XNackMode.__union_variants__ = (XNackSilent, XNackFail, XNackFatal)  #345 (line in Coconut source)
    _coconut_union_XNackMode.__union__ = _coconut_union_XNackMode  #345 (line in Coconut source)
    XNackMode = _coconut_union_XNackMode  #345 (line in Coconut source)

class XNackOpts(_coconut.NamedTuple("XNackOpts", [("xNackRetryCount", 'Maybe[int]'), ("xNackForce", 'bool')])):  #361 (line in Coconut source)
    """
    data XNackOpts = XNackOpts {..}
    """  #364 (line in Coconut source)


    #: defaultXNackOpts :: XNackOpts
    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ('xNackRetryCount', 'xNackForce')  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        xNackRetryCount: Maybe[int]  #361 (line in Coconut source)
        xNackForce: bool  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xNackRetryCount, xNackForce,) = _coconut.data_field_getters(2)  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)
    def __new__(cls, xNackRetryCount: Maybe[int]=nothing, xNackForce: bool=False):  #361 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xNackRetryCount, xNackForce))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #361 (line in Coconut source)
        _field_defaults = {"xNackRetryCount": __new__.__defaults__[0], "xNackForce": __new__.__defaults__[1]}  #361 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xNackRetryCount', 'xNackForce'))  #361 (line in Coconut source)

defaultXNackOpts: XNackOpts = XNackOpts()  #368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def xidmprecord(  #371 (line in Coconut source)
    key: ByteString,  #372 (line in Coconut source)
    producerId: ByteString,  #373 (line in Coconut source)
    idempotencyId: ByteString,  #374 (line in Coconut source)
    streamId: ByteString  #375 (line in Coconut source)
    ) -> Returning[Status]:  #376 (line in Coconut source)
    """
    xidmprecord :: RedisCtx m f => ByteString -> ByteString -> ByteString -> ByteString -> m (f Status)
    -- sets IDMP metadata on an existing stream message
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["XIDMPRECORD", key, producerId, idempotencyId, streamId])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xidmprecord)  #371 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def xnack(  #384 (line in Coconut source)
    key: ByteString,  #385 (line in Coconut source)
    groupName: ByteString,  #386 (line in Coconut source)
    mode: XNackMode,  #387 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString]  #388 (line in Coconut source)
    ) -> Returning[int]:  #389 (line in Coconut source)
    """
    xnack :: RedisCtx m f => ByteString -> ByteString -> XNackMode -> NonEmpty ByteString -> m (f Integer)
    -- releases claimed messages back to the group's PEL without acknowledging them
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(xnackOpts)(key, groupName, mode, messageIds, defaultXNackOpts)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xnack)  #384 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def xnackOpts(  #397 (line in Coconut source)
    key: ByteString,  #398 (line in Coconut source)
    groupName: ByteString,  #399 (line in Coconut source)
    mode: XNackMode,  #400 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString],  #401 (line in Coconut source)
    opts: XNackOpts  #402 (line in Coconut source)
    ) -> Returning[int]:  #403 (line in Coconut source)
    """
    xnackOpts :: RedisCtx m f => ByteString -> ByteString -> XNackMode -> NonEmpty ByteString ->
        XNackOpts -> m (f Integer)
    -- releases claimed messages back to the group's PEL without acknowledging them
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #409 (line in Coconut source)
        int, [  #410 (line in Coconut source)
            "XNACK",  #412 (line in Coconut source)
            key,  #413 (line in Coconut source)
            groupName,  #414 (line in Coconut source)
            mode,  #415 (line in Coconut source)
            *_xEntryIdsBlockArgs(messageIds),  #416 (line in Coconut source)
            *option(opts.xNackRetryCount, "RETRYCOUNT"),  #417 (line in Coconut source)
            *flag(opts.xNackForce, "FORCE")])  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xnackOpts)  #397 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def xgroupCreate(  #423 (line in Coconut source)
    stream: ByteString,  #424 (line in Coconut source)
    groupName: ByteString,  #425 (line in Coconut source)
    startId: ByteString  #426 (line in Coconut source)
    ) -> Returning[Status]:  #427 (line in Coconut source)
    """
    xgroupCreate :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Status)
    -- creates consumer group
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(xgroupCreateOpts)(stream, groupName, startId, defaultXGroupCreateOpts)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xgroupCreate)  #423 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def xgroupCreateOpts(  #435 (line in Coconut source)
    stream: ByteString,  #436 (line in Coconut source)
    groupName: ByteString,  #437 (line in Coconut source)
    startId: ByteString,  #438 (line in Coconut source)
    opts: XGroupCreateOpts  #439 (line in Coconut source)
    ) -> Returning[Status]:  #440 (line in Coconut source)
    """
    xgroupCreateOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> XGroupCreateOpts
        -> m (f Status)
    -- creates consumer group, accepts additional parameters
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #446 (line in Coconut source)
        Status, [  #447 (line in Coconut source)
            "XGROUP",  #449 (line in Coconut source)
            "CREATE",  #450 (line in Coconut source)
            stream,  #451 (line in Coconut source)
            groupName,  #452 (line in Coconut source)
            startId,  #453 (line in Coconut source)
            *flag(opts.xGroupCreateMkStream, "MKSTREAM"),  #454 (line in Coconut source)
            *option(opts.xGroupCreateEntriesRead, "ENTRIESREAD")])  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xgroupCreateOpts)  #435 (line in Coconut source)


class XGroupCreateOpts(_coconut.NamedTuple("XGroupCreateOpts", [("xGroupCreateMkStream", 'bool'), ("xGroupCreateEntriesRead", 'Maybe[ByteString]')])):  #460 (line in Coconut source)
    """
    data XGroupCreateOpts = XGroupCreateOpts {..}
    -- additional parameters of the XGroupCreate
    """  #467 (line in Coconut source)


    #: defaultXGroupCreateOpts :: XGroupCreateOpts
    __slots__ = ()  #460 (line in Coconut source)
    _coconut_is_data = True  #460 (line in Coconut source)
    __match_args__ = ('xGroupCreateMkStream', 'xGroupCreateEntriesRead')  #460 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #460 (line in Coconut source)
    def __eq__(self, other):  #460 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #460 (line in Coconut source)
    def __hash__(self):  #460 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #460 (line in Coconut source)
    if not TYPE_CHECKING:  #460 (line in Coconut source)
        xGroupCreateMkStream: bool  #460 (line in Coconut source)
        xGroupCreateEntriesRead: Maybe[ByteString]  #460 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #460 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #460 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #460 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #460 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #460 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xGroupCreateMkStream, xGroupCreateEntriesRead,) = _coconut.data_field_getters(2)  #460 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #460 (line in Coconut source)
    def __new__(cls,  #460 (line in Coconut source)
        xGroupCreateMkStream: bool=False,  #461 (line in Coconut source)
        xGroupCreateEntriesRead: Maybe[ByteString]=nothing):  #462 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xGroupCreateMkStream, xGroupCreateEntriesRead))  #460 (line in Coconut source)
    if not TYPE_CHECKING:  #460 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #460 (line in Coconut source)
        _field_defaults = {"xGroupCreateMkStream": __new__.__defaults__[0], "xGroupCreateEntriesRead": __new__.__defaults__[1]}  #460 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xGroupCreateMkStream', 'xGroupCreateEntriesRead'))  #460 (line in Coconut source)

defaultXGroupCreateOpts: XGroupCreateOpts = XGroupCreateOpts()  #471 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #471 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def xgroupCreateConsumer(  #474 (line in Coconut source)
    key: ByteString,  #475 (line in Coconut source)
    group: ByteString,  #476 (line in Coconut source)
    consumer: ByteString  #477 (line in Coconut source)
    ) -> Returning[bool]:  #478 (line in Coconut source)
    """
    xgroupCreateConsumer :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Bool)
    -- creates new consumer in the consumers group
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["XGROUP", "CREATECONSUMER", key, group, consumer])  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xgroupCreateConsumer)  #474 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def xgroupSetId(  #486 (line in Coconut source)
    stream: ByteString,  #487 (line in Coconut source)
    group: ByteString,  #488 (line in Coconut source)
    messageId: ByteString  #489 (line in Coconut source)
    ) -> Returning[Status]:  #490 (line in Coconut source)
    """
    xgroupSetId :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Status)
    -- sets last delivered id for a consumer group
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(xgroupSetIdOpts)(stream, group, messageId, defaultXGroupSetIdOpts)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xgroupSetId)  #486 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def xgroupSetIdOpts(  #498 (line in Coconut source)
    stream: ByteString,  #499 (line in Coconut source)
    group: ByteString,  #500 (line in Coconut source)
    messageId: ByteString,  #501 (line in Coconut source)
    opts: XGroupSetIdOpts  #502 (line in Coconut source)
    ) -> Returning[Status]:  #503 (line in Coconut source)
    """
    xgroupSetIdOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> XGroupSetIdOpts ->
        m (f Status)
    -- a variant of the xgroupSetId that allowes to pass additional parameters
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #509 (line in Coconut source)
        Status, [  #510 (line in Coconut source)
            "XGROUP",  #512 (line in Coconut source)
            "SETID",  #513 (line in Coconut source)
            stream,  #514 (line in Coconut source)
            group,  #515 (line in Coconut source)
            messageId,  #516 (line in Coconut source)
            *option(opts.xGroupSetIdEntriesRead, "ENTRIESREAD")])  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xgroupSetIdOpts)  #498 (line in Coconut source)


class XGroupSetIdOpts(_coconut.NamedTuple("XGroupSetIdOpts", [("xGroupSetIdEntriesRead", 'Maybe[ByteString]')])):  #522 (line in Coconut source)
    """
    data XGroupSetIdOpts = XGroupSetIdOpts {..}
    -- additional parameters for the xgroupSetId method
    """  #526 (line in Coconut source)


    #: defaultXGroupSetIdOpts :: XGroupSetIdOpts
    __slots__ = ()  #522 (line in Coconut source)
    _coconut_is_data = True  #522 (line in Coconut source)
    __match_args__ = ('xGroupSetIdEntriesRead',)  #522 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #522 (line in Coconut source)
    def __eq__(self, other):  #522 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #522 (line in Coconut source)
    def __hash__(self):  #522 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #522 (line in Coconut source)
    if not TYPE_CHECKING:  #522 (line in Coconut source)
        xGroupSetIdEntriesRead: Maybe[ByteString]  #522 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #522 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #522 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #522 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #522 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #522 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xGroupSetIdEntriesRead,) = _coconut.data_field_getters(1)  #522 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #522 (line in Coconut source)
    def __new__(cls, xGroupSetIdEntriesRead: Maybe[ByteString]=nothing):  #522 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xGroupSetIdEntriesRead,))  #522 (line in Coconut source)
    if not TYPE_CHECKING:  #522 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #522 (line in Coconut source)
        _field_defaults = {"xGroupSetIdEntriesRead": __new__.__defaults__[0]}  #522 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xGroupSetIdEntriesRead',))  #522 (line in Coconut source)

defaultXGroupSetIdOpts: XGroupSetIdOpts = XGroupSetIdOpts()  #530 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #530 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def xgroupDestroy(stream: ByteString, group: ByteString) -> Returning[bool]:  #533 (line in Coconut source)
    """
    xgroupDestroy :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- destroys a group
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["XGROUP", "DESTROY", stream, group])  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xgroupDestroy)  #533 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def xgroupDelConsumer(  #541 (line in Coconut source)
    stream: ByteString,  #542 (line in Coconut source)
    group: ByteString,  #543 (line in Coconut source)
    consumer: ByteString  #544 (line in Coconut source)
    ) -> Returning[int]:  #545 (line in Coconut source)
    """
    xgroupDelConsumer :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Integer)
    -- delete consumer
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["XGROUP", "DELCONSUMER", stream, group, consumer])  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xgroupDelConsumer)  #541 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def xrange(  #553 (line in Coconut source)
    stream: ByteString,  #554 (line in Coconut source)
    start: ByteString,  #555 (line in Coconut source)
    end: ByteString,  #556 (line in Coconut source)
    count: Maybe[int]  #557 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[StreamsRecord]]:  #558 (line in Coconut source)
    """
    xrange :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Maybe Integer -> m (f [StreamsRecord])
    """  #561 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[StreamsRecord]  #562 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[StreamsRecord]', _coconut_type_expr_3]  #562 (line in Coconut source)
        , ["XRANGE", stream, start, end, *option(count, "COUNT")])  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xrange)  #553 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def xrevRange(  #567 (line in Coconut source)
    stream: ByteString,  #568 (line in Coconut source)
    end: ByteString,  #569 (line in Coconut source)
    start: ByteString,  #570 (line in Coconut source)
    count: Maybe[int]  #571 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[StreamsRecord]]:  #572 (line in Coconut source)
    """
    xrevRange :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Maybe Integer -> m (f
        [StreamsRecord])
    """  #576 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[StreamsRecord]  #577 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[StreamsRecord]', _coconut_type_expr_4]  #577 (line in Coconut source)
        , ["XREVRANGE", stream, end, start, *option(count, "COUNT")])  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xrevRange)  #567 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def xlen(stream: ByteString) -> Returning[int]:  #582 (line in Coconut source)
    """
    xlen :: RedisCtx m f => ByteString -> m (f Integer)
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["XLEN", stream])  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xlen)  #582 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def xpendingSummary(  #589 (line in Coconut source)
    stream: ByteString,  #590 (line in Coconut source)
    group: ByteString  #591 (line in Coconut source)
    ) -> Returning[XPendingSummaryResponse]:  #592 (line in Coconut source)
    """
    xpendingSummary :: RedisCtx m f => ByteString -> ByteString -> m (f XPendingSummaryResponse)
    -- n - number of message beign returned
    """  #596 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(XPendingSummaryResponse, ["XPENDING", stream, group])  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xpendingSummary)  #589 (line in Coconut source)


class XPendingSummaryResponse(_coconut.NamedTuple("XPendingSummaryResponse", [("numPendingMessages", 'int'), ("smallestPendingMessageId", 'bytes'), ("largestPendingMessageId", 'bytes'), ("numPendingMessagesByconsumer", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]')])):  #600 (line in Coconut source)
    """
    data XPendingSummaryResponse = XPendingSummaryResponse {..}
    """  #608 (line in Coconut source)


    __slots__ = ()  #600 (line in Coconut source)
    _coconut_is_data = True  #600 (line in Coconut source)
    __match_args__ = ('numPendingMessages', 'smallestPendingMessageId', 'largestPendingMessageId', 'numPendingMessagesByconsumer')  #600 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #600 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #600 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #600 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #600 (line in Coconut source)
    def __eq__(self, other):  #600 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #600 (line in Coconut source)
    def __hash__(self):  #600 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #600 (line in Coconut source)
    if not TYPE_CHECKING:  #600 (line in Coconut source)
        numPendingMessages: int  #600 (line in Coconut source)
        smallestPendingMessageId: bytes  #600 (line in Coconut source)
        largestPendingMessageId: bytes  #600 (line in Coconut source)
        numPendingMessagesByconsumer: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]  #600 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #600 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #600 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #600 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #600 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #600 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numPendingMessages, smallestPendingMessageId, largestPendingMessageId, numPendingMessagesByconsumer,) = _coconut.data_field_getters(4)  #600 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #600 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numPendingMessages', 'smallestPendingMessageId', 'largestPendingMessageId', 'numPendingMessagesByconsumer'))  #600 (line in Coconut source)

class XPendingDetailOpts(_coconut.NamedTuple("XPendingDetailOpts", [("xPendingDetailConsumer", 'Maybe[ByteString]'), ("xPendingDetailIdle", 'Maybe[int]')])):  #611 (line in Coconut source)
    """
    data XPendingDetailOpts = XPendingDetailOpts {..}
    -- additional parameters of the xpending call family
    """  #618 (line in Coconut source)


    #: defaultXPendingDetailOpts :: XPendingDetailOpts
    __slots__ = ()  #611 (line in Coconut source)
    _coconut_is_data = True  #611 (line in Coconut source)
    __match_args__ = ('xPendingDetailConsumer', 'xPendingDetailIdle')  #611 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #611 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #611 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #611 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #611 (line in Coconut source)
    def __eq__(self, other):  #611 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #611 (line in Coconut source)
    def __hash__(self):  #611 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #611 (line in Coconut source)
    if not TYPE_CHECKING:  #611 (line in Coconut source)
        xPendingDetailConsumer: Maybe[ByteString]  #611 (line in Coconut source)
        xPendingDetailIdle: Maybe[int]  #611 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #611 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #611 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #611 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #611 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #611 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xPendingDetailConsumer, xPendingDetailIdle,) = _coconut.data_field_getters(2)  #611 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #611 (line in Coconut source)
    def __new__(cls,  #611 (line in Coconut source)
        xPendingDetailConsumer: Maybe[ByteString]=nothing,  #612 (line in Coconut source)
        xPendingDetailIdle: Maybe[int]=nothing):  #613 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xPendingDetailConsumer, xPendingDetailIdle))  #611 (line in Coconut source)
    if not TYPE_CHECKING:  #611 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #611 (line in Coconut source)
        _field_defaults = {"xPendingDetailConsumer": __new__.__defaults__[0], "xPendingDetailIdle": __new__.__defaults__[1]}  #611 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xPendingDetailConsumer', 'xPendingDetailIdle'))  #611 (line in Coconut source)

defaultXPendingDetailOpts: XPendingDetailOpts = XPendingDetailOpts()  #622 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #622 (line in Coconut source)


class XPendingDetailRecord(_coconut.NamedTuple("XPendingDetailRecord", [("messageId", 'bytes'), ("consumer", 'bytes'), ("millisSinceLastDelivered", 'int'), ("numTimesDelivered", 'int')])):  #625 (line in Coconut source)
    """
    data XPendingDetailRecord = XPendingDetailRecord {..}
    -- details about message returned by the xpendingDetails
    """  #634 (line in Coconut source)


    __slots__ = ()  #625 (line in Coconut source)
    _coconut_is_data = True  #625 (line in Coconut source)
    __match_args__ = ('messageId', 'consumer', 'millisSinceLastDelivered', 'numTimesDelivered')  #625 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #625 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #625 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #625 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #625 (line in Coconut source)
    def __eq__(self, other):  #625 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #625 (line in Coconut source)
    def __hash__(self):  #625 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #625 (line in Coconut source)
    if not TYPE_CHECKING:  #625 (line in Coconut source)
        messageId: bytes  #625 (line in Coconut source)
        consumer: bytes  #625 (line in Coconut source)
        millisSinceLastDelivered: int  #625 (line in Coconut source)
        numTimesDelivered: int  #625 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #625 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #625 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #625 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #625 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #625 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messageId, consumer, millisSinceLastDelivered, numTimesDelivered,) = _coconut.data_field_getters(4)  #625 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #625 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messageId', 'consumer', 'millisSinceLastDelivered', 'numTimesDelivered'))  #625 (line in Coconut source)

@_coconut_tco  #637 (line in Coconut source)
def xpendingDetail(  #637 (line in Coconut source)
    stream: ByteString,  #638 (line in Coconut source)
    group: ByteString,  #639 (line in Coconut source)
    startId: ByteString,  #640 (line in Coconut source)
    endId: ByteString,  #641 (line in Coconut source)
    count: int,  #642 (line in Coconut source)
    opts: XPendingDetailOpts  #643 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[XPendingDetailRecord]]:  #644 (line in Coconut source)
    """
    xpendingDetail :: RedisCtx m f => ByteString -> ByteString -> ByteString -> ByteString ->
        Integer -> XPendingDetailOpts -> m (f [XPendingDetailRecord])
    -- n - number of messages returned
    """  #649 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[XPendingDetailRecord]  #650 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[XPendingDetailRecord]', _coconut_type_expr_5], [  #650 (line in Coconut source)
            "XPENDING",  #653 (line in Coconut source)
            stream,  #654 (line in Coconut source)
            group,  #655 (line in Coconut source)
            *option(opts.xPendingDetailIdle, "IDLE"),  #656 (line in Coconut source)
            startId,  #657 (line in Coconut source)
            endId,  #658 (line in Coconut source)
            count,  #659 (line in Coconut source)
            *option(opts.xPendingDetailConsumer)])  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xpendingDetail)  #637 (line in Coconut source)


class XClaimOpts(_coconut.NamedTuple("XClaimOpts", [("xclaimIdle", 'Maybe[int]'), ("xclaimTime", 'Maybe[int]'), ("xclaimRetryCount", 'Maybe[int]'), ("xclaimForce", 'bool')])):  #665 (line in Coconut source)
    """
    data XClaimOpts = XClaimOpts {..}
    """  #673 (line in Coconut source)


    #: defaultXClaimOpts :: XClaimOpts
    __slots__ = ()  #665 (line in Coconut source)
    _coconut_is_data = True  #665 (line in Coconut source)
    __match_args__ = ('xclaimIdle', 'xclaimTime', 'xclaimRetryCount', 'xclaimForce')  #665 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #665 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #665 (line in Coconut source)
    def __eq__(self, other):  #665 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #665 (line in Coconut source)
    def __hash__(self):  #665 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #665 (line in Coconut source)
    if not TYPE_CHECKING:  #665 (line in Coconut source)
        xclaimIdle: Maybe[int]  #665 (line in Coconut source)
        xclaimTime: Maybe[int]  #665 (line in Coconut source)
        xclaimRetryCount: Maybe[int]  #665 (line in Coconut source)
        xclaimForce: bool  #665 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #665 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #665 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #665 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #665 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #665 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xclaimIdle, xclaimTime, xclaimRetryCount, xclaimForce,) = _coconut.data_field_getters(4)  #665 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #665 (line in Coconut source)
    def __new__(cls,  #665 (line in Coconut source)
        xclaimIdle: Maybe[int]=nothing,  #666 (line in Coconut source)
        xclaimTime: Maybe[int]=nothing,  #667 (line in Coconut source)
        xclaimRetryCount: Maybe[int]=nothing,  #668 (line in Coconut source)
        xclaimForce: bool=False):  #669 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xclaimIdle, xclaimTime, xclaimRetryCount, xclaimForce))  #665 (line in Coconut source)
    if not TYPE_CHECKING:  #665 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #665 (line in Coconut source)
        _field_defaults = {"xclaimIdle": __new__.__defaults__[0], "xclaimTime": __new__.__defaults__[1], "xclaimRetryCount": __new__.__defaults__[2], "xclaimForce": __new__.__defaults__[3]}  #665 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xclaimIdle', 'xclaimTime', 'xclaimRetryCount', 'xclaimForce'))  #665 (line in Coconut source)

defaultXClaimOpts: XClaimOpts = XClaimOpts()  #677 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #677 (line in Coconut source)


def _xclaimRequest(  #680 (line in Coconut source)
    stream: ByteString,  #681 (line in Coconut source)
    group: ByteString,  #682 (line in Coconut source)
    consumer: ByteString,  #683 (line in Coconut source)
    minIdleTime: int,  #684 (line in Coconut source)
    opts: XClaimOpts,  #685 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString]  #686 (line in Coconut source)
    ) -> T.List[T.Any]:  #687 (line in Coconut source)
    return [  #688 (line in Coconut source)
        "XCLAIM",  #689 (line in Coconut source)
        stream,  #690 (line in Coconut source)
        group,  #691 (line in Coconut source)
        consumer,  #692 (line in Coconut source)
        minIdleTime,  #693 (line in Coconut source)
        *messageIds,  #694 (line in Coconut source)
        *option(opts.xclaimIdle, "IDLE"),  #695 (line in Coconut source)
        *option(opts.xclaimTime, "TIME"),  #696 (line in Coconut source)
        *option(opts.xclaimRetryCount, "RETRYCOUNT"),  #697 (line in Coconut source)
        *((["FORCE",] if opts.xclaimForce else []))]  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xclaimRequest)  #680 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def xclaim(  #702 (line in Coconut source)
    stream: ByteString,  #703 (line in Coconut source)
    group: ByteString,  #704 (line in Coconut source)
    consumer: ByteString,  #705 (line in Coconut source)
    minIdleTime: int,  #706 (line in Coconut source)
    opts: XClaimOpts,  #707 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString]  #708 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[StreamsRecord]]:  #709 (line in Coconut source)
    """
    xclaim :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer -> XClaimOpts ->
        [ByteString] -> m (f [StreamsRecord])
    """  #713 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[StreamsRecord]  #714 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[StreamsRecord]', _coconut_type_expr_6],  #714 (line in Coconut source)
        _xclaimRequest(stream, group, consumer, minIdleTime, opts, messageIds))  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xclaim)  #702 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def xclaimJustIds(  #720 (line in Coconut source)
    stream: ByteString,  #721 (line in Coconut source)
    group: ByteString,  #722 (line in Coconut source)
    consumer: ByteString,  #723 (line in Coconut source)
    minIdleTime: int,  #724 (line in Coconut source)
    opts: XClaimOpts,  #725 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString]  #726 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[bytes]]:  #727 (line in Coconut source)
    """
    xclaimJustIds :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer ->
        XClaimOpts -> [ByteString] -> m (f [ByteString])
    """  #731 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #732 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_7], [  #732 (line in Coconut source)
            *_xclaimRequest(stream, group, consumer, minIdleTime, opts, messageIds),  #735 (line in Coconut source)
            "JUSTID"])  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xclaimJustIds)  #720 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def xautoclaim(  #741 (line in Coconut source)
    key: ByteString,  #742 (line in Coconut source)
    group: ByteString,  #743 (line in Coconut source)
    consumer: ByteString,  #744 (line in Coconut source)
    min_idle_time: int,  #745 (line in Coconut source)
    start: ByteString  #746 (line in Coconut source)
    ) -> Returning[XAutoclaimStreamsResult]:  #747 (line in Coconut source)
    """
    xautoclaim :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer -> ByteString
        -> m (f XAutoclaimStreamsResult)
    -- transfers ownership of pending stream entries that match the specified
    --  criteria
    """  #753 (line in Coconut source)
    return _coconut_tail_call_of(xautoclaimOpts)(key, group, consumer, min_idle_time, start, defaultXAutoclaimOpts)  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xautoclaim)  #741 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def xautoclaimOpts(  #757 (line in Coconut source)
    key: ByteString,  #758 (line in Coconut source)
    group: ByteString,  #759 (line in Coconut source)
    consumer: ByteString,  #760 (line in Coconut source)
    min_idle_time: int,  #761 (line in Coconut source)
    start: ByteString,  #762 (line in Coconut source)
    opts: XAutoclaimOpts  #763 (line in Coconut source)
    ) -> Returning[XAutoclaimStreamsResult]:  #764 (line in Coconut source)
    """
    xautoclaimOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer ->
        ByteString -> XAutoclaimOpts -> m (f XAutoclaimStreamsResult)
    -- /O(1) if count is small/
    """  #769 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #770 (line in Coconut source)
        XAutoclaimStreamsResult, [  #771 (line in Coconut source)
            "XAUTOCLAIM",  #773 (line in Coconut source)
            key,  #774 (line in Coconut source)
            group,  #775 (line in Coconut source)
            consumer,  #776 (line in Coconut source)
            min_idle_time,  #777 (line in Coconut source)
            start,  #778 (line in Coconut source)
            *option(opts.xAutoclaimCount, "COUNT")])  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xautoclaimOpts)  #757 (line in Coconut source)


class XAutoclaimOpts(_coconut.NamedTuple("XAutoclaimOpts", [("xAutoclaimCount", 'Maybe[int]')])):  #784 (line in Coconut source)
    """
    data XAutoclaimOpts = XAutoclaimOpts {..}
    -- additional parameters
    """  #788 (line in Coconut source)


    #: defaultXAutoclaimOpts :: XAutoclaimOpts
    __slots__ = ()  #784 (line in Coconut source)
    _coconut_is_data = True  #784 (line in Coconut source)
    __match_args__ = ('xAutoclaimCount',)  #784 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #784 (line in Coconut source)
    def __eq__(self, other):  #784 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #784 (line in Coconut source)
    def __hash__(self):  #784 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #784 (line in Coconut source)
    if not TYPE_CHECKING:  #784 (line in Coconut source)
        xAutoclaimCount: Maybe[int]  #784 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #784 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #784 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #784 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #784 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #784 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xAutoclaimCount,) = _coconut.data_field_getters(1)  #784 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #784 (line in Coconut source)
    def __new__(cls, xAutoclaimCount: Maybe[int]=nothing):  #784 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xAutoclaimCount,))  #784 (line in Coconut source)
    if not TYPE_CHECKING:  #784 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #784 (line in Coconut source)
        _field_defaults = {"xAutoclaimCount": __new__.__defaults__[0]}  #784 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xAutoclaimCount',))  #784 (line in Coconut source)

defaultXAutoclaimOpts: XAutoclaimOpts = XAutoclaimOpts()  #792 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #792 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #795 (line in Coconut source)
if TYPE_CHECKING:  #795 (line in Coconut source)
    class _coconut_data_fields_XAutoclaimResult(_coconut.typing.Tuple['bytes', '_coconut.typing.Sequence[_coconut_typevar_A_0]', '_coconut.typing.Sequence[bytes]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #795 (line in Coconut source)
        __match_args__ = ('xAutoclaimResultId', 'xAutoclaimClaimedMessages', 'xAutoclaimDeletedMessages')  #795 (line in Coconut source)
        def __new__(cls,  #795 (line in Coconut source)
            xAutoclaimResultId: 'bytes',  #796 (line in Coconut source)
            xAutoclaimClaimedMessages: '_coconut.typing.Sequence[_coconut_typevar_A_0]',  #797 (line in Coconut source)
            xAutoclaimDeletedMessages: '_coconut.typing.Sequence[bytes]'):  #798 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #795 (line in Coconut source)
        @_coconut.property  #795 (line in Coconut source)
        def xAutoclaimResultId(self) -> 'bytes':  #795 (line in Coconut source)
            raise _coconut.NotImplementedError()  #795 (line in Coconut source)
        @_coconut.property  #795 (line in Coconut source)
        def xAutoclaimClaimedMessages(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #795 (line in Coconut source)
            raise _coconut.NotImplementedError()  #795 (line in Coconut source)
        @_coconut.property  #795 (line in Coconut source)
        def xAutoclaimDeletedMessages(self) -> '_coconut.typing.Sequence[bytes]':  #795 (line in Coconut source)
            raise _coconut.NotImplementedError()  #795 (line in Coconut source)
else:  #795 (line in Coconut source)
    class _coconut_data_fields_XAutoclaimResult(_coconut.NamedTuple("XAutoclaimResult", [("xAutoclaimResultId", 'bytes'), ("xAutoclaimClaimedMessages", '_coconut.typing.Sequence[_coconut_typevar_A_0]'), ("xAutoclaimDeletedMessages", '_coconut.typing.Sequence[bytes]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #795 (line in Coconut source)
        __slots__ = ()  #795 (line in Coconut source)
class XAutoclaimResult(_coconut_data_fields_XAutoclaimResult[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #795 (line in Coconut source)
    """
    data XAutoclaimResult resultFormat = XAutoclaimResult {..}
    -- result of the xautoclaim family of calls: where to go on from, what was
    --  claimed, and what was pending but had been deleted
    """  #804 (line in Coconut source)


    #: type XAutoclaimStreamsResult = XAutoclaimResult StreamsRecord
    __slots__ = ()  #795 (line in Coconut source)
    _coconut_is_data = True  #795 (line in Coconut source)
    __match_args__ = ('xAutoclaimResultId', 'xAutoclaimClaimedMessages', 'xAutoclaimDeletedMessages')  #795 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #795 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #795 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #795 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #795 (line in Coconut source)
    def __eq__(self, other):  #795 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #795 (line in Coconut source)
    def __hash__(self):  #795 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #795 (line in Coconut source)
    if not TYPE_CHECKING:  #795 (line in Coconut source)
        xAutoclaimResultId: bytes  #795 (line in Coconut source)
        xAutoclaimClaimedMessages: _coconut.typing.Sequence[_coconut_typevar_A_0]  #795 (line in Coconut source)
        xAutoclaimDeletedMessages: _coconut.typing.Sequence[bytes]  #795 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #795 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #795 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #795 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #795 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #795 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xAutoclaimResultId, xAutoclaimClaimedMessages, xAutoclaimDeletedMessages,) = _coconut.data_field_getters(3)  #795 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #795 (line in Coconut source)
    def __new__(cls,  #795 (line in Coconut source)
        xAutoclaimResultId: bytes,  #796 (line in Coconut source)
        xAutoclaimClaimedMessages: _coconut.typing.Sequence[_coconut_typevar_A_0],  #797 (line in Coconut source)
        xAutoclaimDeletedMessages: _coconut.typing.Sequence[bytes]=[]):  #798 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xAutoclaimResultId, xAutoclaimClaimedMessages, xAutoclaimDeletedMessages))  #795 (line in Coconut source)
    if not TYPE_CHECKING:  #795 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #795 (line in Coconut source)
        _field_defaults = {"xAutoclaimDeletedMessages": __new__.__defaults__[0]}  #795 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xAutoclaimResultId', 'xAutoclaimClaimedMessages', 'xAutoclaimDeletedMessages'))  #795 (line in Coconut source)

if TYPE_CHECKING:  #808 (line in Coconut source)
    XAutoclaimStreamsResult = _coconut.TypeAliasType("XAutoclaimStreamsResult", 'XAutoclaimResult[StreamsRecord]')  # type: _coconut.typing.TypeAlias  #808 (line in Coconut source)
else:  #808 (line in Coconut source)
    XAutoclaimStreamsResult = _coconut_type_alias('XAutoclaimStreamsResult', 'XAutoclaimResult[StreamsRecord]', _coconut.globals())  #808 (line in Coconut source)



@_coconut_tco  #811 (line in Coconut source)
def xautoclaimJustIds(  #811 (line in Coconut source)
    key: ByteString,  #812 (line in Coconut source)
    group: ByteString,  #813 (line in Coconut source)
    consumer: ByteString,  #814 (line in Coconut source)
    min_idle_time: int,  #815 (line in Coconut source)
    start: ByteString  #816 (line in Coconut source)
    ) -> Returning[XAutoclaimJustIdsResult]:  #817 (line in Coconut source)
    """
    xautoclaimJustIds :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer ->
        ByteString -> m (f XAutoclaimJustIdsResult)
    -- transfers ownership of pending stream entries that match the specified
    --  criteria
    """  #823 (line in Coconut source)
    return _coconut_tail_call_of(xautoclaimJustIdsOpts)(  #824 (line in Coconut source)
        key, group, consumer, min_idle_time, start, defaultXAutoclaimOpts)  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xautoclaimJustIds)  #811 (line in Coconut source)


@_coconut_tco  #829 (line in Coconut source)
def xautoclaimJustIdsOpts(  #829 (line in Coconut source)
    key: ByteString,  #830 (line in Coconut source)
    group: ByteString,  #831 (line in Coconut source)
    consumer: ByteString,  #832 (line in Coconut source)
    min_idle_time: int,  #833 (line in Coconut source)
    start: ByteString,  #834 (line in Coconut source)
    opts: XAutoclaimOpts  #835 (line in Coconut source)
    ) -> Returning[XAutoclaimJustIdsResult]:  #836 (line in Coconut source)
    """
    xautoclaimJustIdsOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer ->
        ByteString -> XAutoclaimOpts -> m (f XAutoclaimJustIdsResult)
    -- /O(1) if count is small/ Transfers ownership of pending stream entries that
    --  match the specified criteria
    """  #842 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #843 (line in Coconut source)
        XAutoclaimJustIdsResult, [  #844 (line in Coconut source)
            "XAUTOCLAIM",  #846 (line in Coconut source)
            key,  #847 (line in Coconut source)
            group,  #848 (line in Coconut source)
            consumer,  #849 (line in Coconut source)
            min_idle_time,  #850 (line in Coconut source)
            start,  #851 (line in Coconut source)
            *option(opts.xAutoclaimCount, "COUNT"),  #852 (line in Coconut source)
            "JUSTID"])  #853 (line in Coconut source)


#: type XAutoclaimJustIdsResult = XAutoclaimResult ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(xautoclaimJustIdsOpts)  #829 (line in Coconut source)


if TYPE_CHECKING:  #859 (line in Coconut source)
    XAutoclaimJustIdsResult = _coconut.TypeAliasType("XAutoclaimJustIdsResult", 'XAutoclaimResult[bytes]')  # type: _coconut.typing.TypeAlias  #859 (line in Coconut source)
else:  #859 (line in Coconut source)
    XAutoclaimJustIdsResult = _coconut_type_alias('XAutoclaimJustIdsResult', 'XAutoclaimResult[bytes]', _coconut.globals())  #859 (line in Coconut source)



class XInfoConsumersResponse(_coconut.NamedTuple("XInfoConsumersResponse", [("xinfoConsumerName", 'bytes'), ("xinfoConsumerNumPendingMessages", 'int'), ("xinfoConsumerIdleTime", 'int'), ("xinfoConsumerInactive", 'Maybe[int]')])):  #862 (line in Coconut source)
    """
    data XInfoConsumersResponse = XInfoConsumersResponse {..}
    -- data structure that is returned as a result of xinfoConsumers
    """  #871 (line in Coconut source)

    __slots__ = ()  #862 (line in Coconut source)
    _coconut_is_data = True  #862 (line in Coconut source)
    __match_args__ = ('xinfoConsumerName', 'xinfoConsumerNumPendingMessages', 'xinfoConsumerIdleTime', 'xinfoConsumerInactive')  #862 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #862 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #862 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #862 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #862 (line in Coconut source)
    def __eq__(self, other):  #862 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #862 (line in Coconut source)
    def __hash__(self):  #862 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #862 (line in Coconut source)
    if not TYPE_CHECKING:  #862 (line in Coconut source)
        xinfoConsumerName: bytes  #862 (line in Coconut source)
        xinfoConsumerNumPendingMessages: int  #862 (line in Coconut source)
        xinfoConsumerIdleTime: int  #862 (line in Coconut source)
        xinfoConsumerInactive: Maybe[int]  #862 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #862 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #862 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #862 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #862 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #862 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xinfoConsumerName, xinfoConsumerNumPendingMessages, xinfoConsumerIdleTime, xinfoConsumerInactive,) = _coconut.data_field_getters(4)  #862 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #862 (line in Coconut source)

    @staticmethod  #873 (line in Coconut source)
    @_coconut_tco  #874 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, XInfoConsumersResponse]:  #874 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #874 (line in Coconut source)
            XInfoConsumersResponse, ["name", "pending", "idle", "inactive"], r)  #875 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xinfoConsumerName', 'xinfoConsumerNumPendingMessages', 'xinfoConsumerIdleTime', 'xinfoConsumerInactive'))  #874 (line in Coconut source)

@_coconut_tco  #879 (line in Coconut source)
def xinfoConsumers(  #879 (line in Coconut source)
    stream: ByteString,  #880 (line in Coconut source)
    group: ByteString  #881 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[XInfoConsumersResponse]]:  #882 (line in Coconut source)
    """
    xinfoConsumers :: RedisCtx m f => ByteString -> ByteString -> m (f [XInfoConsumersResponse])
    -- returns information about the list of the consumers beloging to the consumer
    --  group
    """  #887 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[XInfoConsumersResponse]  #888 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[XInfoConsumersResponse]', _coconut_type_expr_8], ["XINFO", "CONSUMERS", stream, group])  #888 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xinfoConsumers)  #879 (line in Coconut source)


class XInfoGroupsResponse(_coconut.NamedTuple("XInfoGroupsResponse", [("xinfoGroupsGroupName", 'bytes'), ("xinfoGroupsNumConsumers", 'int'), ("xinfoGroupsNumPendingMessages", 'int'), ("xinfoGroupsLastDeliveredMessageId", 'bytes'), ("xinfoGroupsEntriesRead", 'Maybe[int]'), ("xinfoGroupsLag", 'Maybe[int]')])):  #891 (line in Coconut source)
    """
    data XInfoGroupsResponse = XInfoGroupsResponse {..}
    -- result of the xinfoGroups call
    """  #902 (line in Coconut source)

    __slots__ = ()  #891 (line in Coconut source)
    _coconut_is_data = True  #891 (line in Coconut source)
    __match_args__ = ('xinfoGroupsGroupName', 'xinfoGroupsNumConsumers', 'xinfoGroupsNumPendingMessages', 'xinfoGroupsLastDeliveredMessageId', 'xinfoGroupsEntriesRead', 'xinfoGroupsLag')  #891 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #891 (line in Coconut source)
    def __eq__(self, other):  #891 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #891 (line in Coconut source)
    def __hash__(self):  #891 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #891 (line in Coconut source)
    if not TYPE_CHECKING:  #891 (line in Coconut source)
        xinfoGroupsGroupName: bytes  #891 (line in Coconut source)
        xinfoGroupsNumConsumers: int  #891 (line in Coconut source)
        xinfoGroupsNumPendingMessages: int  #891 (line in Coconut source)
        xinfoGroupsLastDeliveredMessageId: bytes  #891 (line in Coconut source)
        xinfoGroupsEntriesRead: Maybe[int]  #891 (line in Coconut source)
        xinfoGroupsLag: Maybe[int]  #891 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #891 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #891 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #891 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #891 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #891 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xinfoGroupsGroupName, xinfoGroupsNumConsumers, xinfoGroupsNumPendingMessages, xinfoGroupsLastDeliveredMessageId, xinfoGroupsEntriesRead, xinfoGroupsLag,) = _coconut.data_field_getters(6)  #891 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #891 (line in Coconut source)

    @staticmethod  #904 (line in Coconut source)
    @_coconut_tco  #905 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, XInfoGroupsResponse]:  #905 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #905 (line in Coconut source)
            XInfoGroupsResponse,  #906 (line in Coconut source)
            ["name", "consumers", "pending", "last-delivered-id", "entries-read", "lag"],  #907 (line in Coconut source)
            r)  #908 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xinfoGroupsGroupName', 'xinfoGroupsNumConsumers', 'xinfoGroupsNumPendingMessages', 'xinfoGroupsLastDeliveredMessageId', 'xinfoGroupsEntriesRead', 'xinfoGroupsLag'))  #905 (line in Coconut source)

@_coconut_tco  #912 (line in Coconut source)
def xinfoGroups(stream: ByteString) -> Returning[_coconut.typing.Sequence[XInfoGroupsResponse]]:  #912 (line in Coconut source)
    """
    xinfoGroups :: RedisCtx m f => ByteString -> m (f [XInfoGroupsResponse])
    -- returns information about the groups
    """  #916 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[XInfoGroupsResponse]  #917 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[XInfoGroupsResponse]', _coconut_type_expr_9], ["XINFO", "GROUPS", stream])  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xinfoGroups)  #912 (line in Coconut source)


class _coconut_union_XInfoStreamResponse(_coconut.union_base):  #920 (line in Coconut source)
    """
    data XInfoStreamResponse = XInfoStreamResponse {..} | XInfoStreamEmptyResponse {..}
    -- information about a stream; an empty one has no first and last entry.
    --  (Haskell's XInfoStreamResponse constructor is XInfoStreamFullResponse here)
    """  #925 (line in Coconut source)

    __slots__ = ()  #920 (line in Coconut source)
    if TYPE_CHECKING:  #920 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XInfoStreamFullResponse], _coconut.typing.Type[XInfoStreamEmptyResponse]], ...]]'  #920 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XInfoStreamResponse]]'  #920 (line in Coconut source)
    else:  #920 (line in Coconut source)
        _coconut_union_variants = ('XInfoStreamFullResponse', 'XInfoStreamEmptyResponse')  #920 (line in Coconut source)

    @staticmethod  #952 (line in Coconut source)
    @_coconut_tco  #953 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, T.Any]:  #953 (line in Coconut source)
        full = record(  #954 (line in Coconut source)
            XInfoStreamFullResponse, [*_STREAM_INFO, "first-entry", "last-entry"], r)  #955 (line in Coconut source)
        if (isinstance)(full, Right):  #957 (line in Coconut source)
            return full  #957 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #957 (line in Coconut source)
            XInfoStreamEmptyResponse, _STREAM_INFO, r)  #958 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #920 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_XInfoStreamResponse = _coconut.class_named(_coconut_py_str('XInfoStreamResponse'))(_coconut_union_XInfoStreamResponse)  #920 (line in Coconut source)
class XInfoStreamFullResponse(_coconut_union_XInfoStreamResponse, _coconut.NamedTuple("XInfoStreamFullResponse", [("xinfoStreamLength", 'int'), ("xinfoStreamRadixTreeKeys", 'int'), ("xinfoStreamRadixTreeNodes", 'int'), ("xinfoMaxDeletedEntryId", 'Maybe[bytes]'), ("xinfoEntriesAdded", 'Maybe[int]'), ("xinfoRecordedFirstEntryId", 'Maybe[bytes]'), ("xinfoStreamNumGroups", 'int'), ("xinfoStreamLastEntryId", 'bytes'), ("xinfoStreamFirstEntry", 'StreamsRecord'), ("xinfoStreamLastEntry", 'StreamsRecord')]), _coconut.union_variant):  #927 (line in Coconut source)
    __slots__ = ()  #927 (line in Coconut source)
    _coconut_is_data = True  #927 (line in Coconut source)
    __match_args__ = ('xinfoStreamLength', 'xinfoStreamRadixTreeKeys', 'xinfoStreamRadixTreeNodes', 'xinfoMaxDeletedEntryId', 'xinfoEntriesAdded', 'xinfoRecordedFirstEntryId', 'xinfoStreamNumGroups', 'xinfoStreamLastEntryId', 'xinfoStreamFirstEntry', 'xinfoStreamLastEntry')  #927 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #927 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #927 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #927 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #927 (line in Coconut source)
    def __eq__(self, other):  #927 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #927 (line in Coconut source)
    def __hash__(self):  #927 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #927 (line in Coconut source)
    if not TYPE_CHECKING:  #927 (line in Coconut source)
        xinfoStreamLength: int  #927 (line in Coconut source)
        xinfoStreamRadixTreeKeys: int  #927 (line in Coconut source)
        xinfoStreamRadixTreeNodes: int  #927 (line in Coconut source)
        xinfoMaxDeletedEntryId: Maybe[bytes]  #927 (line in Coconut source)
        xinfoEntriesAdded: Maybe[int]  #927 (line in Coconut source)
        xinfoRecordedFirstEntryId: Maybe[bytes]  #927 (line in Coconut source)
        xinfoStreamNumGroups: int  #927 (line in Coconut source)
        xinfoStreamLastEntryId: bytes  #927 (line in Coconut source)
        xinfoStreamFirstEntry: StreamsRecord  #927 (line in Coconut source)
        xinfoStreamLastEntry: StreamsRecord  #927 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #927 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #927 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #927 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #927 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #927 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xinfoStreamLength, xinfoStreamRadixTreeKeys, xinfoStreamRadixTreeNodes, xinfoMaxDeletedEntryId, xinfoEntriesAdded, xinfoRecordedFirstEntryId, xinfoStreamNumGroups, xinfoStreamLastEntryId, xinfoStreamFirstEntry, xinfoStreamLastEntry,) = _coconut.data_field_getters(10)  #927 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #927 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xinfoStreamLength', 'xinfoStreamRadixTreeKeys', 'xinfoStreamRadixTreeNodes', 'xinfoMaxDeletedEntryId', 'xinfoEntriesAdded', 'xinfoRecordedFirstEntryId', 'xinfoStreamNumGroups', 'xinfoStreamLastEntryId', 'xinfoStreamFirstEntry', 'xinfoStreamLastEntry'))  #927 (line in Coconut source)

class XInfoStreamEmptyResponse(_coconut_union_XInfoStreamResponse, _coconut.NamedTuple("XInfoStreamEmptyResponse", [("xinfoStreamLength", 'int'), ("xinfoStreamRadixTreeKeys", 'int'), ("xinfoStreamRadixTreeNodes", 'int'), ("xinfoMaxDeletedEntryId", 'Maybe[bytes]'), ("xinfoEntriesAdded", 'Maybe[int]'), ("xinfoRecordedFirstEntryId", 'Maybe[bytes]'), ("xinfoStreamNumGroups", 'int'), ("xinfoStreamLastEntryId", 'bytes')]), _coconut.union_variant):  #940 (line in Coconut source)
    __slots__ = ()  #940 (line in Coconut source)
    _coconut_is_data = True  #940 (line in Coconut source)
    __match_args__ = ('xinfoStreamLength', 'xinfoStreamRadixTreeKeys', 'xinfoStreamRadixTreeNodes', 'xinfoMaxDeletedEntryId', 'xinfoEntriesAdded', 'xinfoRecordedFirstEntryId', 'xinfoStreamNumGroups', 'xinfoStreamLastEntryId')  #940 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #940 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #940 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #940 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #940 (line in Coconut source)
    def __eq__(self, other):  #940 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #940 (line in Coconut source)
    def __hash__(self):  #940 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #940 (line in Coconut source)
    if not TYPE_CHECKING:  #940 (line in Coconut source)
        xinfoStreamLength: int  #940 (line in Coconut source)
        xinfoStreamRadixTreeKeys: int  #940 (line in Coconut source)
        xinfoStreamRadixTreeNodes: int  #940 (line in Coconut source)
        xinfoMaxDeletedEntryId: Maybe[bytes]  #940 (line in Coconut source)
        xinfoEntriesAdded: Maybe[int]  #940 (line in Coconut source)
        xinfoRecordedFirstEntryId: Maybe[bytes]  #940 (line in Coconut source)
        xinfoStreamNumGroups: int  #940 (line in Coconut source)
        xinfoStreamLastEntryId: bytes  #940 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #940 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #940 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #940 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #940 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #940 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xinfoStreamLength, xinfoStreamRadixTreeKeys, xinfoStreamRadixTreeNodes, xinfoMaxDeletedEntryId, xinfoEntriesAdded, xinfoRecordedFirstEntryId, xinfoStreamNumGroups, xinfoStreamLastEntryId,) = _coconut.data_field_getters(8)  #940 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #940 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xinfoStreamLength', 'xinfoStreamRadixTreeKeys', 'xinfoStreamRadixTreeNodes', 'xinfoMaxDeletedEntryId', 'xinfoEntriesAdded', 'xinfoRecordedFirstEntryId', 'xinfoStreamNumGroups', 'xinfoStreamLastEntryId'))  #940 (line in Coconut source)

if TYPE_CHECKING:  #920 (line in Coconut source)
    XInfoStreamResponse = XInfoStreamFullResponse | XInfoStreamEmptyResponse  #920 (line in Coconut source)
else:  #920 (line in Coconut source)
    _coconut_union_XInfoStreamResponse.__union_variants__ = (XInfoStreamFullResponse, XInfoStreamEmptyResponse)  #920 (line in Coconut source)
    _coconut_union_XInfoStreamResponse.__union__ = _coconut_union_XInfoStreamResponse  #920 (line in Coconut source)
    XInfoStreamResponse = _coconut_union_XInfoStreamResponse  #920 (line in Coconut source)

_STREAM_INFO = (  #962 (line in Coconut source)
    "length",  #963 (line in Coconut source)
    "radix-tree-keys",  #964 (line in Coconut source)
    "radix-tree-nodes",  #965 (line in Coconut source)
    "max-deleted-entry-id",  #966 (line in Coconut source)
    "entries-added",  #967 (line in Coconut source)
    "recorded-first-entry-id",  #968 (line in Coconut source)
    "groups",  #969 (line in Coconut source)
    "last-generated-id")  #970 (line in Coconut source)


@_coconut_tco  #974 (line in Coconut source)
def xinfoStream(stream: ByteString) -> Returning[XInfoStreamResponse]:  #974 (line in Coconut source)
    """
    xinfoStream :: RedisCtx m f => ByteString -> m (f XInfoStreamResponse)
    -- get info about a stream
    """  #978 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(XInfoStreamResponse, ["XINFO", "STREAM", stream])  #979 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xinfoStream)  #974 (line in Coconut source)


@_coconut_tco  #982 (line in Coconut source)
def xdel(stream: ByteString, messageIds: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #982 (line in Coconut source)
    """
    xdel :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- delete messages from a stream
    """  #986 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["XDEL", stream, *messageIds])  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdel)  #982 (line in Coconut source)


@_coconut_tco  #990 (line in Coconut source)
def xdelex(  #990 (line in Coconut source)
    stream: ByteString,  #991 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString]  #992 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[XEntryDeletionResult]]:  #993 (line in Coconut source)
    """
    xdelex :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [XEntryDeletionResult])
    -- conditionally deletes entries from a stream
    """  #997 (line in Coconut source)
    return _coconut_tail_call_of(xdelexOpts)(stream, messageIds, defaultXEntryDeletionOpts)  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdelex)  #990 (line in Coconut source)


@_coconut_tco  #1001 (line in Coconut source)
def xdelexOpts(  #1001 (line in Coconut source)
    stream: ByteString,  #1002 (line in Coconut source)
    messageIds: _coconut.typing.Sequence[ByteString],  #1003 (line in Coconut source)
    opts: XEntryDeletionOpts  #1004 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[XEntryDeletionResult]]:  #1005 (line in Coconut source)
    """
    xdelexOpts :: RedisCtx m f => ByteString -> NonEmpty ByteString -> XEntryDeletionOpts -> m (f
        [XEntryDeletionResult])
    -- conditionally deletes entries from a stream
    """  #1010 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[XEntryDeletionResult]  #1011 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[XEntryDeletionResult]', _coconut_type_expr_10], [  #1011 (line in Coconut source)
            "XDELEX",  #1014 (line in Coconut source)
            stream,  #1015 (line in Coconut source)
            *_xEntryDeletionOptsToArgs(opts),  #1016 (line in Coconut source)
            *_xEntryIdsBlockArgs(messageIds)])  #1017 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdelexOpts)  #1001 (line in Coconut source)


@_coconut_tco  #1022 (line in Coconut source)
def xtrim(stream: ByteString, opts: TrimOpts) -> Returning[int]:  #1022 (line in Coconut source)
    """
    xtrim :: RedisCtx m f => ByteString -> TrimOpts -> m (f Integer)
    -- set the upper bound for number of messages in a stream
    """  #1026 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["XTRIM", stream, *_internalTrimArgToList(opts)])  #1027 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xtrim)  #1022 (line in Coconut source)


__all__ = [  #1030 (line in Coconut source)
    "XReadOpts",  #1031 (line in Coconut source)
    "defaultXreadOpts",  #1032 (line in Coconut source)
    "XReadResponse",  #1033 (line in Coconut source)
    "StreamsRecord",  #1034 (line in Coconut source)
    "xadd",  #1035 (line in Coconut source)
    "xaddOpts",  #1036 (line in Coconut source)
    "TrimOpts",  #1037 (line in Coconut source)
    "XAddOpts",  #1038 (line in Coconut source)
    "defaultXAddOpts",  #1039 (line in Coconut source)
    "TrimStrategy",  #1040 (line in Coconut source)
    "TrimMaxlen",  #1041 (line in Coconut source)
    "TrimMinId",  #1042 (line in Coconut source)
    "TrimType",  #1043 (line in Coconut source)
    "TrimExact",  #1044 (line in Coconut source)
    "TrimApprox",  #1045 (line in Coconut source)
    "trimOpts",  #1046 (line in Coconut source)
    "xread",  #1047 (line in Coconut source)
    "xreadOpts",  #1048 (line in Coconut source)
    "xreadGroup",  #1049 (line in Coconut source)
    "XReadGroupOpts",  #1050 (line in Coconut source)
    "defaultXReadGroupOpts",  #1051 (line in Coconut source)
    "xreadGroupOpts",  #1052 (line in Coconut source)
    "xack",  #1053 (line in Coconut source)
    "xackdel",  #1054 (line in Coconut source)
    "xackdelOpts",  #1055 (line in Coconut source)
    "XRefPolicy",  #1056 (line in Coconut source)
    "XRefPolicyKeepRef",  #1057 (line in Coconut source)
    "XRefPolicyDelRef",  #1058 (line in Coconut source)
    "XRefPolicyAcked",  #1059 (line in Coconut source)
    "XEntryDeletionOpts",  #1060 (line in Coconut source)
    "defaultXEntryDeletionOpts",  #1061 (line in Coconut source)
    "XEntryDeletionResult",  #1062 (line in Coconut source)
    "XEntryDeletionResultNotFound",  #1063 (line in Coconut source)
    "XEntryDeletionResultDeleted",  #1064 (line in Coconut source)
    "XEntryDeletionResultNotDeleted",  #1065 (line in Coconut source)
    "XCfgSetOpts",  #1066 (line in Coconut source)
    "defaultXCfgSetOpts",  #1067 (line in Coconut source)
    "xcfgset",  #1068 (line in Coconut source)
    "XNackMode",  #1069 (line in Coconut source)
    "XNackSilent",  #1070 (line in Coconut source)
    "XNackFail",  #1071 (line in Coconut source)
    "XNackFatal",  #1072 (line in Coconut source)
    "XNackOpts",  #1073 (line in Coconut source)
    "defaultXNackOpts",  #1074 (line in Coconut source)
    "xidmprecord",  #1075 (line in Coconut source)
    "xnack",  #1076 (line in Coconut source)
    "xnackOpts",  #1077 (line in Coconut source)
    "xgroupCreate",  #1078 (line in Coconut source)
    "xgroupCreateOpts",  #1079 (line in Coconut source)
    "XGroupCreateOpts",  #1080 (line in Coconut source)
    "defaultXGroupCreateOpts",  #1081 (line in Coconut source)
    "xgroupCreateConsumer",  #1082 (line in Coconut source)
    "xgroupSetId",  #1083 (line in Coconut source)
    "xgroupSetIdOpts",  #1084 (line in Coconut source)
    "XGroupSetIdOpts",  #1085 (line in Coconut source)
    "defaultXGroupSetIdOpts",  #1086 (line in Coconut source)
    "xgroupDestroy",  #1087 (line in Coconut source)
    "xgroupDelConsumer",  #1088 (line in Coconut source)
    "xrange",  #1089 (line in Coconut source)
    "xrevRange",  #1090 (line in Coconut source)
    "xlen",  #1091 (line in Coconut source)
    "xpendingSummary",  #1092 (line in Coconut source)
    "XPendingSummaryResponse",  #1093 (line in Coconut source)
    "XPendingDetailOpts",  #1094 (line in Coconut source)
    "defaultXPendingDetailOpts",  #1095 (line in Coconut source)
    "XPendingDetailRecord",  #1096 (line in Coconut source)
    "xpendingDetail",  #1097 (line in Coconut source)
    "XClaimOpts",  #1098 (line in Coconut source)
    "defaultXClaimOpts",  #1099 (line in Coconut source)
    "xclaim",  #1100 (line in Coconut source)
    "xclaimJustIds",  #1101 (line in Coconut source)
    "xautoclaim",  #1102 (line in Coconut source)
    "xautoclaimOpts",  #1103 (line in Coconut source)
    "XAutoclaimOpts",  #1104 (line in Coconut source)
    "defaultXAutoclaimOpts",  #1105 (line in Coconut source)
    "XAutoclaimResult",  #1106 (line in Coconut source)
    "XAutoclaimStreamsResult",  #1107 (line in Coconut source)
    "xautoclaimJustIds",  #1108 (line in Coconut source)
    "xautoclaimJustIdsOpts",  #1109 (line in Coconut source)
    "XAutoclaimJustIdsResult",  #1110 (line in Coconut source)
    "XInfoConsumersResponse",  #1111 (line in Coconut source)
    "xinfoConsumers",  #1112 (line in Coconut source)
    "XInfoGroupsResponse",  #1113 (line in Coconut source)
    "xinfoGroups",  #1114 (line in Coconut source)
    "XInfoStreamResponse",  #1115 (line in Coconut source)
    "XInfoStreamFullResponse",  #1116 (line in Coconut source)
    "XInfoStreamEmptyResponse",  #1117 (line in Coconut source)
    "xinfoStream",  #1118 (line in Coconut source)
    "xdel",  #1119 (line in Coconut source)
    "xdelex",  #1120 (line in Coconut source)
    "xdelexOpts",  #1121 (line in Coconut source)
    "xtrim"]  #1122 (line in Coconut source)
