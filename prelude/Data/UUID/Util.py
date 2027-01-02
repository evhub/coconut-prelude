#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4fae9913

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/UUID/Util.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.UUID.Util (the uuid package): what's inside of a UUID.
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



from prelude.base.types import Maybe  #5 (line in Coconut source)
from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.Data.UUID import UUID  #6 (line in Coconut source)
from prelude.Data.UUID import fromByteString  #6 (line in Coconut source)
from prelude.Data.UUID import toByteString  #6 (line in Coconut source)


class UnpackedUUID(_coconut.NamedTuple("UnpackedUUID", [("time_low", 'int'), ("time_mid", 'int'), ("time_hi_and_version", 'int'), ("clock_seq_hi_res", 'int'), ("clock_seq_low", 'int'), ("node_0", 'int'), ("node_1", 'int'), ("node_2", 'int'), ("node_3", 'int'), ("node_4", 'int'), ("node_5", 'int')])):  #9 (line in Coconut source)
    """
    data UnpackedUUID = UnpackedUUID
        {time_low :: Word32, time_mid, time_hi_and_version :: Word16,
         clock_seq_hi_res, clock_seq_low, node_0, ..., node_5 :: Word8}
    """  #26 (line in Coconut source)


    __slots__ = ()  #9 (line in Coconut source)
    _coconut_is_data = True  #9 (line in Coconut source)
    __match_args__ = ('time_low', 'time_mid', 'time_hi_and_version', 'clock_seq_hi_res', 'clock_seq_low', 'node_0', 'node_1', 'node_2', 'node_3', 'node_4', 'node_5')  #9 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #9 (line in Coconut source)
    def __eq__(self, other):  #9 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #9 (line in Coconut source)
    def __hash__(self):  #9 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #9 (line in Coconut source)
    if not TYPE_CHECKING:  #9 (line in Coconut source)
        time_low: int  #9 (line in Coconut source)
        time_mid: int  #9 (line in Coconut source)
        time_hi_and_version: int  #9 (line in Coconut source)
        clock_seq_hi_res: int  #9 (line in Coconut source)
        clock_seq_low: int  #9 (line in Coconut source)
        node_0: int  #9 (line in Coconut source)
        node_1: int  #9 (line in Coconut source)
        node_2: int  #9 (line in Coconut source)
        node_3: int  #9 (line in Coconut source)
        node_4: int  #9 (line in Coconut source)
        node_5: int  #9 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #9 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #9 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #9 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #9 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #9 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (time_low, time_mid, time_hi_and_version, clock_seq_hi_res, clock_seq_low, node_0, node_1, node_2, node_3, node_4, node_5,) = _coconut.data_field_getters(11)  #9 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #9 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('time_low', 'time_mid', 'time_hi_and_version', 'clock_seq_hi_res', 'clock_seq_low', 'node_0', 'node_1', 'node_2', 'node_3', 'node_4', 'node_5'))  #9 (line in Coconut source)

def unpack(uuid: UUID) -> UnpackedUUID:  #29 (line in Coconut source)
    """
    unpack :: UUID -> UnpackedUUID
    """  #32 (line in Coconut source)
    _coconut_where_bs_0 = toByteString(uuid)  #39 (line in Coconut source)


    return UnpackedUUID(  #33 (line in Coconut source)
        int.from_bytes(_coconut_where_bs_0[:4], "big"),  #34 (line in Coconut source)
        int.from_bytes(_coconut_where_bs_0[4:6], "big"),  #35 (line in Coconut source)
        int.from_bytes(_coconut_where_bs_0[6:8], "big"),  #36 (line in Coconut source)
        *_coconut_where_bs_0[8:])  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #29 (line in Coconut source)


def pack(u: UnpackedUUID) -> UUID:  #42 (line in Coconut source)
    """
    pack :: UnpackedUUID -> UUID
    """  #45 (line in Coconut source)
    _coconut_where_bs_1 = (  #47 (line in Coconut source)
        u.time_low.to_bytes(4, "big")  #48 (line in Coconut source)
        + u.time_mid.to_bytes(2, "big")  #49 (line in Coconut source)
        + u.time_hi_and_version.to_bytes(2, "big"))  #50 (line in Coconut source)
    _coconut_match_to_0 = fromByteString(_coconut_where_bs_1 + bytes(tuple(u)[3:]))  #52 (line in Coconut source)
    _coconut_match_check_0 = False  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        _coconut_match_set_name_uuid = _coconut.unmatched  #52 (line in Coconut source)
        _coconut_where_uuid_0 = _coconut.unmatched  #52 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #52 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #52 (line in Coconut source)
            _coconut_match_set_name_uuid = _coconut_match_temp_0[0]  #52 (line in Coconut source)
            _coconut_match_check_0 = True  #52 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #52 (line in Coconut source)
            _coconut_match_check_0 = None  #52 (line in Coconut source)
            _coconut_match_left_out_0 = (_coconut_match_to_0, Just, 'Just', 1, ())  #52 (line in Coconut source)
    if _coconut_match_check_0:  #52 (line in Coconut source)
        _coconut_where_uuid_0 = _coconut_match_set_name_uuid  #52 (line in Coconut source)
    if not _coconut_match_check_0:  #52 (line in Coconut source)
        raise _coconut_MatchError('Just(uuid) = fromByteString(bs + bytes(tuple(u)[3:]))', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #52 (line in Coconut source)



    return _coconut_where_uuid_0  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #42 (line in Coconut source)


def version(uuid: UUID) -> int:  #55 (line in Coconut source)
    """
    version :: UUID -> Int
    -- which kind of UUID it is: 4 for the ones from Data.UUID.V4, and so on
    """  #59 (line in Coconut source)
    return unpack(uuid).time_hi_and_version >> 12  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(version)  #55 (line in Coconut source)


class MAC(_coconut.NamedTuple("MAC", [("a", 'int'), ("b", 'int'), ("c", 'int'), ("d", 'int'), ("e", 'int'), ("f", 'int')])):  #63 (line in Coconut source)
    """
    data MAC = MAC Word8 Word8 Word8 Word8 Word8 Word8
    -- (from the network-info package) the address of a network card
    """  #67 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c', 'd', 'e', 'f')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        a: int  #63 (line in Coconut source)
        b: int  #63 (line in Coconut source)
        c: int  #63 (line in Coconut source)
        d: int  #63 (line in Coconut source)
        e: int  #63 (line in Coconut source)
        f: int  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c, d, e, f,) = _coconut.data_field_getters(6)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    def __show__(self) -> str:  #68 (line in Coconut source)
        return ":".join([f"{byte:02x}" for byte in tuple(self)])  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c', 'd', 'e', 'f'))  #68 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def extractMac(uuid: UUID) -> Maybe[MAC]:  #71 (line in Coconut source)
    """
    extractMac :: UUID -> Maybe MAC
    -- the address of the computer that a version 1 UUID comes from
    """  #75 (line in Coconut source)
    if version(uuid) == 1:  #76 (line in Coconut source)
        return _coconut_tail_call_of(Just)(MAC(*tuple(unpack(uuid))[5:]))  #76 (line in Coconut source)
    return nothing  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractMac)  #71 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def extractTime(uuid: UUID) -> Maybe[int]:  #79 (line in Coconut source)
    """
    extractTime :: UUID -> Maybe Int64
    -- when a version 1 UUID was made, in tenths of a microsecond since
    --  October 15, 1582, when the Gregorian calendar started
    """  #84 (line in Coconut source)
    _coconut_where_u_0 = unpack(uuid)  #90 (line in Coconut source)


    if version(uuid) == 1:  #87 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_u_0.time_hi_and_version & 0x0FFF) << 48 | _coconut_where_u_0.time_mid << 32 | _coconut_where_u_0.time_low)  #86 (line in Coconut source)
    return nothing  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractTime)  #79 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def setTime(uuid: UUID, time: int) -> Maybe[UUID]:  #93 (line in Coconut source)
    """
    setTime :: (Integral a, Bits a) => UUID -> a -> Maybe UUID
    -- a version 1 UUID, for another time
    """  #97 (line in Coconut source)
    _coconut_where_changed_0 = UnpackedUUID(  #99 (line in Coconut source)
        time & 0xFFFFFFFF,  #100 (line in Coconut source)
        time >> 32 & 0xFFFF,  #101 (line in Coconut source)
        0x1000 | time >> 48 & 0x0FFF,  #102 (line in Coconut source)
        *tuple(unpack(uuid))[3:])  #103 (line in Coconut source)


    if version(uuid) == 1:  #98 (line in Coconut source)
        return _coconut_tail_call_of(Just)(pack(_coconut_where_changed_0))  #98 (line in Coconut source)
    return nothing  #98 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTime)  #93 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "UnpackedUUID",  #108 (line in Coconut source)
    "unpack",  #109 (line in Coconut source)
    "pack",  #110 (line in Coconut source)
    "version",  #111 (line in Coconut source)
    "MAC",  #112 (line in Coconut source)
    "extractMac",  #113 (line in Coconut source)
    "extractTime",  #114 (line in Coconut source)
    "setTime"]  #115 (line in Coconut source)
