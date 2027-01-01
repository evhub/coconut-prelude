#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe76d7813

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Network/DNS/Decode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.DNS.Decode (the dns package): messages from bytes.

A record's time (that of a signature) has only 32 bits, so a time has to be
known that it isn't far from: decodeAt takes that, and decode goes by a time
that works until 2136.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import liftA2  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.foldable import mapM  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Control.Monad import replicateM  #15 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #16 (line in Coconut source)
from prelude.Data.Binary.Get import bytesRead  #16 (line in Coconut source)
from prelude.Data.Binary.Get import getByteString  #16 (line in Coconut source)
from prelude.Data.Binary.Get import getWord8  #16 (line in Coconut source)
from prelude.Data.Binary.Get import getWord16be  #16 (line in Coconut source)
from prelude.Data.Binary.Get import getRemainingLazyByteString  #16 (line in Coconut source)
from prelude.Data.Binary.Get import getWord32be  #16 (line in Coconut source)
from prelude.Data.Binary.Get import isEmpty  #16 (line in Coconut source)
from prelude.Data.Binary.Get import isolate  #16 (line in Coconut source)
from prelude.Data.Binary.Get import runGetOrFail  #16 (line in Coconut source)
from prelude.Data.Binary.Get import skip  #16 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #29 (line in Coconut source)
from prelude.Data.IP import IPv4  #30 (line in Coconut source)
from prelude.Data.IP import IPv6  #30 (line in Coconut source)
from prelude.Data.IP import makeAddrRange  #30 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.DNS.Types")  # NOQA (nearly all of them)  #31 (line in Coconut source)
from prelude.Network.DNS.Types import *  # NOQA (nearly all of them)  #31 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (nearly all of them)  #31 (line in Coconut source)
from prelude.Network.DNS.Utils import _unparse_label  #32 (line in Coconut source)


#: the time that decode goes by: 2^32 - 868306448 seconds, halfway to when it wouldn't work
_MIDDLE = 3426660848  #36 (line in Coconut source)


class _Message(_coconut.NamedTuple("_Message", [("raw", 'bytes'), ("now", 'int'), ("start", 'int')])):  #39 (line in Coconut source)
    """All of a message, for the names that are elsewhere in it, and the time."""  #40 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('raw', 'now', 'start')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        raw: bytes  #39 (line in Coconut source)
        now: int  #39 (line in Coconut source)
        start: int  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (raw, now, start,) = _coconut.data_field_getters(3)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls, raw: bytes, now: int, start: int=0):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (raw, now, start))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #39 (line in Coconut source)
        _field_defaults = {"start": __new__.__defaults__[0]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('raw', 'now', 'start'))  #39 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def _failed(message: str) -> Get[T.Any]:  #43 (line in Coconut source)
    return _coconut_tail_call_of(Get.__fail__)(message)  #43 (line in Coconut source)


# Domains:


#: how long a name can be, and how many times it can be continued elsewhere
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #43 (line in Coconut source)


_MAX_LENGTH = 255  #50 (line in Coconut source)
_MAX_HOPS = 127  #51 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _name_at(raw: bytes, pos: int, sep: str, limit: int, hops: int) -> (_coconut.typing.Tuple[str, int, int]):  #54 (line in Coconut source)
        """
    The name at a position, or why there's none, the length that it would have if it
    were all in one place, and the position after it. A pointer can only be to
    something before the name that it's in.
    """  #54 (line in Coconut source)

        if pos >= len(raw):  #61 (line in Coconut source)
            return _bad_name(  #61 (line in Coconut source)
                "malformed or truncated input")  #62 (line in Coconut source)
        if raw[pos] == 0:  #64 (line in Coconut source)
            return (".", 1, pos + 1)  #64 (line in Coconut source)
        if raw[pos] >= 0xc0:  #65 (line in Coconut source)
            target = int.from_bytes(raw[pos:pos + 2], "big") & 0x3fff  #66 (line in Coconut source)
            problem = (  #67 (line in Coconut source)
                "malformed or truncated input"  #68 (line in Coconut source)
                if pos + 2 > len(raw)  #69 (line in Coconut source)
                else "invalid name compression pointer"  #70 (line in Coconut source)
                if target >= limit  #71 (line in Coconut source)
                else "too many name compression pointers"  #72 (line in Coconut source)
                if hops >= _MAX_HOPS  #73 (line in Coconut source)
                else None)  #74 (line in Coconut source)
            name, _coconut_case_size_0, _ = (  #76 (line in Coconut source)
                _name_at(raw, target, sep, target, hops + 1)  #77 (line in Coconut source)
                if problem is None  #78 (line in Coconut source)
                else _bad_name(problem))  #79 (line in Coconut source)
            return (name, _coconut_case_size_0, pos + 2)  #81 (line in Coconut source)
        # (labels of another kind, that nobody uses)
        if raw[pos] >= 0x40:  #83 (line in Coconut source)
            return ("", 1, pos + 1)  #83 (line in Coconut source)
        start = pos + 1  #85 (line in Coconut source)
        end = start + raw[pos]  #86 (line in Coconut source)
        label = (  #87 (line in Coconut source)
            _unparse_label(sep, raw[start:end])  #88 (line in Coconut source)
            if end <= len(raw)  #89 (line in Coconut source)
            else _bad_name("malformed or truncated input"))  #90 (line in Coconut source)
        rest, _coconut_case_size_1, after = _name_at(raw, end, ".", limit, hops)  #92 (line in Coconut source)
        full_size = end - pos + _coconut_case_size_1  #93 (line in Coconut source)
        return (  #94 (line in Coconut source)
            (label + "." if rest == "." else label + sep + rest, full_size, after)  #95 (line in Coconut source)
            if full_size <= _MAX_LENGTH  #96 (line in Coconut source)
            else _bad_name("domain name too long"))  #97 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 raw, pos, sep, limit, hops', {"raw": 'bytes', "pos": 'int', "sep": 'str', "limit": 'int', "hops": 'int', "return": '(_coconut.typing.Tuple[str, int, int])'})  #54 (line in Coconut source)
    def _name_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    The name at a position, or why there's none, the length that it would have if it
    were all in one place, and the position after it. A pointer can only be to
    something before the name that it's in.
    """  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("raw" not in _coconut_match_kwargs) and ("pos" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[1]  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #61 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #61 (line in Coconut source)
                if pos >= len(raw):  #61 (line in Coconut source)

                    return _coconut_tail_call_of(_bad_name)(  #61 (line in Coconut source)
                        "malformed or truncated input")  #62 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut_match_check_0 = False  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("raw" not in _coconut_match_kwargs) and ("pos" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[1]  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #64 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #64 (line in Coconut source)
                if raw[pos] == 0:  #64 (line in Coconut source)

                    return (".", 1, pos + 1)  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_0 = False  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("raw" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("sep" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("hops" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("raw")  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #65 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sep")  #65 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("limit")  #65 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("hops")  #65 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_match_temp_0  #65 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_1  #65 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_2  #65 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_3  #65 (line in Coconut source)
                _coconut_match_set_name_hops = _coconut_match_temp_4  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #65 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #65 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #65 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #65 (line in Coconut source)
                hops = _coconut_match_set_name_hops  #65 (line in Coconut source)
                if raw[pos] >= 0xc0:  #65 (line in Coconut source)

                    target = int.from_bytes(raw[pos:pos + 2], "big") & 0x3fff  #66 (line in Coconut source)
                    problem = (  #67 (line in Coconut source)
                        "malformed or truncated input"  #68 (line in Coconut source)
                        if pos + 2 > len(raw)  #69 (line in Coconut source)
                        else "invalid name compression pointer"  #70 (line in Coconut source)
                        if target >= limit  #71 (line in Coconut source)
                        else "too many name compression pointers"  #72 (line in Coconut source)
                        if hops >= _MAX_HOPS  #73 (line in Coconut source)
                        else None)  #74 (line in Coconut source)
                    name, size, _ = (  #76 (line in Coconut source)
                        _name_at(raw, target, sep, target, hops + 1)  #77 (line in Coconut source)
                        if problem is None  #78 (line in Coconut source)
                        else _bad_name(problem))  #79 (line in Coconut source)
                    return (name, size, pos + 2)  #81 (line in Coconut source)

                else:  #65 (line in Coconut source)
                    _coconut_match_check_0 = False  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("raw" not in _coconut_match_kwargs) and ("pos" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[1]  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #83 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #83 (line in Coconut source)
                if raw[pos] >= 0x40:  #83 (line in Coconut source)

                    return ("", 1, pos + 1)  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_0 = False  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("raw" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("sep" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("hops" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("raw")  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #84 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sep")  #84 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("limit")  #84 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("hops")  #84 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_match_temp_5  #84 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_6  #84 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_7  #84 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_8  #84 (line in Coconut source)
                _coconut_match_set_name_hops = _coconut_match_temp_9  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #84 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #84 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #84 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #84 (line in Coconut source)
                hops = _coconut_match_set_name_hops  #84 (line in Coconut source)

                start = pos + 1  #85 (line in Coconut source)
                end = start + raw[pos]  #86 (line in Coconut source)
                label = (  #87 (line in Coconut source)
                    _unparse_label(sep, raw[start:end])  #88 (line in Coconut source)
                    if end <= len(raw)  #89 (line in Coconut source)
                    else _bad_name("malformed or truncated input"))  #90 (line in Coconut source)
                rest, size, after = _name_at(raw, end, ".", limit, hops)  #92 (line in Coconut source)
                full_size = end - pos + size  #93 (line in Coconut source)
                if full_size <= _MAX_LENGTH:  #96 (line in Coconut source)
                    return (label + "." if rest == "." else label + sep + rest, full_size, after)  #95 (line in Coconut source)
                return _coconut_tail_call_of(_bad_name)("domain name too long")  #97 (line in Coconut source)



        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_at', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




def _bad_name(message: str) -> T.Never:  #101 (line in Coconut source)
    raise DecodeError(message)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bad_name)  #101 (line in Coconut source)


@do  #105 (line in Coconut source)
@_coconut_lazy_annotated  #106 (line in Coconut source)
async def _get_name(msg: _Message, sep: str) -> Get[Domain]:  #106 (line in Coconut source)
    pos = msg.start + await bytesRead  #107 (line in Coconut source)
    found = safe_call(_name_at, msg.raw, pos, sep, pos, 0)  #108 (line in Coconut source)
    if found.error is not None:  #109 (line in Coconut source)
        return _failed(found.error.args[0])  #110 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[str, int, int])  #111 (line in Coconut source)
    name, _, end = T.cast(_coconut.Annotated['(_coconut.tuple[str, int, int])', _coconut_type_expr_0], found.result)  #111 (line in Coconut source)
    return skip(end - pos).__fmap__(lambda _: name)  #112 (line in Coconut source)



@_coconut_tco  #115 (line in Coconut source)
def _domain(msg: _Message) -> Get[Domain]:  #115 (line in Coconut source)
    return _coconut_tail_call_of(_get_name)(msg, ".")  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_domain)  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _mailbox(msg: _Message) -> Get[Mailbox]:  #118 (line in Coconut source)
    return _coconut_tail_call_of(_get_name)(msg, "@")  #118 (line in Coconut source)


# Messages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mailbox)  #118 (line in Coconut source)


@do  #124 (line in Coconut source)
@_coconut_lazy_annotated  #125 (line in Coconut source)
async def _response(msg: _Message) -> Get[DNSMessage]:  #125 (line in Coconut source)
    hd = await _header  #126 (line in Coconut source)
    qdCount, anCount, nsCount, arCount = await replicateM(4, getWord16be)  #127 (line in Coconut source)
    questions = await _exactly(qdCount, _question(msg))  #128 (line in Coconut source)
    answers = await _exactly(anCount, _record(msg))  #129 (line in Coconut source)
    authorities = await _exactly(nsCount, _record(msg))  #130 (line in Coconut source)
    additional = await _exactly(arCount, _record(msg))  #131 (line in Coconut source)
    options = [rr for rr in additional if rr.rrtype == OPT]  #132 (line in Coconut source)
    eh, rcode = _edns(hd.flags.rcode, options)  #133 (line in Coconut source)
    return Get.__pure__(  #134 (line in Coconut source)
        DNSMessage(  #135 (line in Coconut source)
            hd._replace(flags=hd.flags._replace(rcode=rcode)),  #136 (line in Coconut source)
            eh,  #137 (line in Coconut source)
            questions,  #138 (line in Coconut source)
            answers,  #139 (line in Coconut source)
            authorities,  #140 (line in Coconut source)
            [rr for rr in additional if rr.rrtype != OPT]  #141 (line in Coconut source)
            if (isinstance)(eh, EDNSheader)  #142 (line in Coconut source)
            else additional))  #143 (line in Coconut source)



if TYPE_CHECKING:  #148 (line in Coconut source)
    def _edns(rcode: RCODE, options: _coconut.typing.Sequence[ResourceRecord]) -> (_coconut.typing.Tuple[AnyEDNSheader, RCODE]):  #148 (line in Coconut source)
        """EDNS's settings from the records that could have them, and the whole result."""  #148 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ResourceRecord, 'ResourceRecord', 5)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, RD_OPT, 'RD_OPT', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((options,)))  #151 (line in Coconut source)
        if _coconut.isinstance(options, _coconut.abc.Sequence) and not _coconut.isinstance(options, (_coconut.str, _coconut.bytes)) and _coconut.len(options) == 0:  #151 (line in Coconut source)
            return (NoEDNS(), rcode)  #151 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((options,)))  #152 (line in Coconut source)
        if _coconut.isinstance(options, _coconut.abc.Sequence) and not _coconut.isinstance(options, (_coconut.str, _coconut.bytes)) and _coconut.len(options) == 1 and _coconut.bool():  #152 (line in Coconut source)
            _coconut_case_item_0 = options[0]  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ResourceRecord)  #152 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResourceRecord)(_coconut_case_item_0))[0]  #152 (line in Coconut source)
            assert _coconut_case_item_1 == "."  #152 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResourceRecord)(_coconut_case_item_0))[4]  #152 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, RD_OPT)  #152 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(ResourceRecord)(_coconut_case_item_0))[2]  #152 (line in Coconut source)
            ttl = _coconut.data_fields_tuple(_coconut.fields_of(ResourceRecord)(_coconut_case_item_0))[3]  #152 (line in Coconut source)
            _coconut_case_options_0 = _coconut.data_fields_tuple(_coconut.fields_of(RD_OPT)(_coconut_case_item_2))[0]  #152 (line in Coconut source)
            return (EDNSheader(EDNS(ttl >> 16 & 0xff, size, bool(ttl >> 15 & 1), _coconut_case_options_0)),  #153 (line in Coconut source)
                RCODE(ttl >> 24 << 4 | rcode.fromRCODE))  #154 (line in Coconut source)
        return (InvalidEDNS(), BadRCODE)  #156 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_match_params('2 rcode, options', {"rcode": 'RCODE', "options": '_coconut.typing.Sequence[ResourceRecord]', "return": '(_coconut.typing.Tuple[AnyEDNSheader, RCODE])'})  #148 (line in Coconut source)
    def _edns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """EDNS's settings from the records that could have them, and the whole result."""  #148 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        if not _coconut_match_check_1:  #151 (line in Coconut source)
            if not TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #151 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #151 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rcode" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                    _coconut_match_set_name_rcode = _coconut_match_args[0]  #151 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #151 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_1 = True  #151 (line in Coconut source)
                if _coconut_match_check_1:  #151 (line in Coconut source)
                    rcode = _coconut_match_set_name_rcode  #151 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #151 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(rcode, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)

                    return (NoEDNS(), rcode)  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #152 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rcode" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                    _coconut_match_set_name_rcode = _coconut_match_args[0]  #152 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #152 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 1):  #152 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #152 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, ResourceRecord if TYPE_CHECKING or _coconut_type(ResourceRecord) is _coconut_type else _coconut_checkable(ResourceRecord)):  #152 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, ResourceRecord, 'ResourceRecord', 5)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                            if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == "."):  #152 (line in Coconut source)
                                _coconut_match_set_name_size = _coconut_match_temp_13[2]  #152 (line in Coconut source)
                                _coconut_match_set_name_ttl = _coconut_match_temp_13[3]  #152 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_temp_13[4]  #152 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_14, RD_OPT if TYPE_CHECKING or _coconut_type(RD_OPT) is _coconut_type else _coconut_checkable(RD_OPT)):  #152 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, RD_OPT, 'RD_OPT', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                                    if _coconut_match_temp_15 is not None:  #152 (line in Coconut source)
                                        _coconut_match_set_name_options = _coconut_match_temp_15[0]  #152 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                            _coconut_match_check_1 = True  #152 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #152 (line in Coconut source)
                                        _coconut_match_check_1 = None  #152 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_14, RD_OPT, 'RD_OPT', 1, ())  #152 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #152 (line in Coconut source)
                                _coconut_match_check_1 = None  #152 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_12, ResourceRecord, 'ResourceRecord', 5, ())  #152 (line in Coconut source)
                if _coconut_match_check_1:  #152 (line in Coconut source)
                    rcode = _coconut_match_set_name_rcode  #152 (line in Coconut source)
                    size = _coconut_match_set_name_size  #152 (line in Coconut source)
                    ttl = _coconut_match_set_name_ttl  #152 (line in Coconut source)
                    options = _coconut_match_set_name_options  #152 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #152 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(rcode, [ResourceRecord(".", _, size, ttl, RD_OPT(options))])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)

                    return (EDNSheader(EDNS(ttl >> 16 & 0xff, size, bool(ttl >> 15 & 1), options)),  #153 (line in Coconut source)
                        RCODE(ttl >> 24 << 4 | rcode.fromRCODE))  #154 (line in Coconut source)

        if not _coconut_match_check_1:  #156 (line in Coconut source)
            if _coconut_match_args_len == 2:  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)

                return (InvalidEDNS(), BadRCODE)  #156 (line in Coconut source)



        if not _coconut_match_check_1:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _edns', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #148 (line in Coconut source)




@do  #159 (line in Coconut source)
@_coconut_lazy_annotated  #160 (line in Coconut source)
async def _get_flags() -> Get[DNSFlags]:  #160 (line in Coconut source)
    word = await getWord16be  #161 (line in Coconut source)
    _coconut_case_match_to_0 = toOPCODE(word >> 11 & 0xf)  #162 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #163 (line in Coconut source)
    if TYPE_CHECKING:  #163 (line in Coconut source)
        _coconut_match_set_name_op = _coconut.unmatched  #163 (line in Coconut source)
        op = _coconut.unmatched  #163 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #163 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #163 (line in Coconut source)
            _coconut_match_set_name_op = _coconut_match_temp_16[0]  #163 (line in Coconut source)
            _coconut_case_match_check_0 = True  #163 (line in Coconut source)
    if _coconut_case_match_check_0:  #163 (line in Coconut source)
        op = _coconut_match_set_name_op  #163 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #163 (line in Coconut source)
        _coconut_where_bit_0 = lambda n: bool(word >> n & 1)  #177 (line in Coconut source)
        return Get.__pure__(  #164 (line in Coconut source)
            DNSFlags(  #165 (line in Coconut source)
                QR_Response() if _coconut_where_bit_0(15) else QR_Query(),  #166 (line in Coconut source)
                op, _coconut_where_bit_0(10), _coconut_where_bit_0(9), _coconut_where_bit_0(8),  #167 (line in Coconut source)
                _coconut_where_bit_0(7),  #171 (line in Coconut source)
                RCODE(word & 0xf), _coconut_where_bit_0(5), _coconut_where_bit_0(4)))  #172 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #178 (line in Coconut source)
        return _failed(f"Unsupported header opcode: {word >> 11 & 0xf}")  #179 (line in Coconut source)



_flags: Get[DNSFlags] = _get_flags()  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)

_header: Get[DNSHeader] = liftA2(DNSHeader, getWord16be, _flags)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)

_type: Get[TYPE] = getWord16be.__fmap__(TYPE)  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)


@do  #189 (line in Coconut source)
@_coconut_lazy_annotated  #190 (line in Coconut source)
async def _question(msg: _Message) -> Get[Question]:  #190 (line in Coconut source)
    name = await _domain(msg)  #191 (line in Coconut source)
    tp = await _type  #192 (line in Coconut source)
    return getWord16be.__fmap__(lambda _: Question(name, tp))  #193 (line in Coconut source)



@do  #196 (line in Coconut source)
@_coconut_lazy_annotated  #197 (line in Coconut source)
async def _record(msg: _Message) -> Get[ResourceRecord]:  #197 (line in Coconut source)
    name = await _domain(msg)  #198 (line in Coconut source)
    tp = await _type  #199 (line in Coconut source)
    cls = await getWord16be  #200 (line in Coconut source)
    ttl = await getWord32be  #201 (line in Coconut source)
    size = await getWord16be  #202 (line in Coconut source)
    # (in an isolate, bytesRead starts again)
    start = msg.start + await bytesRead  #204 (line in Coconut source)
    rd = await isolate(size, _rdata(msg._replace(start=start), tp, size))  #205 (line in Coconut source)
    return Get.__pure__(ResourceRecord(name, tp, cls, ttl, rd))  #206 (line in Coconut source)



@_coconut_tco  #209 (line in Coconut source)
def _counted() -> Get[bytes]:  #209 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(getByteString)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counted)  #209 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #212 (line in Coconut source)

def _cons(x: _coconut_typevar_X_0, xs: T.List[_coconut_typevar_X_0]) -> T.List[_coconut_typevar_X_0]:  #212 (line in Coconut source)
    return [x, *xs]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #212 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def _many(p: Get[_coconut_typevar_X_1]) -> Get[T.List[_coconut_typevar_X_1]]:  #215 (line in Coconut source)
    """As many as there are in what's been isolated."""  #216 (line in Coconut source)
    return _coconut_tail_call_of(isEmpty.__bind__)(  #217 (line in Coconut source)
        lambda ended: Get.__pure__([]) if ended else liftA2(_cons, p, _many(p)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_many)  #215 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #223 (line in Coconut source)

@do  #222 (line in Coconut source)
@_coconut_lazy_annotated  #223 (line in Coconut source)
async def _exactly(  #223 (line in Coconut source)
    n: int,  #224 (line in Coconut source)
    p: Get[_coconut_typevar_X_2],  #225 (line in Coconut source)
    found: T.Tuple[_coconut_typevar_X_2, ...]=()  #226 (line in Coconut source)
    ) -> Get[T.List[_coconut_typevar_X_2]]:  #227 (line in Coconut source)
    """That many, unless one of them can't be read (so a wrong number costs nothing)."""  #228 (line in Coconut source)
    if n == len(found):  #229 (line in Coconut source)
        return Get.__pure__(list(found))  #230 (line in Coconut source)
    x = await p  #231 (line in Coconut source)
    return _exactly(n, p, (*found, x))  #232 (line in Coconut source)



if TYPE_CHECKING:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def _rdata(msg: _Message, tp: TYPE, size: int) -> Get[RData]:  #235 (line in Coconut source)

        if _coconut.bool():  #237 (line in Coconut source)
            return getWord32be.__fmap__(_coconut_base_compose(IPv4, (RD_A, 0, False)))  #237 (line in Coconut source)
        if _coconut.bool():  #238 (line in Coconut source)
            return getByteString(16).__fmap__(  #238 (line in Coconut source)
                lambda bs: RD_AAAA(IPv6(int.from_bytes(bs, "big"))))  #239 (line in Coconut source)
        if _coconut.bool():  #241 (line in Coconut source)
            return _domain(msg).__fmap__(RD_NS)  #241 (line in Coconut source)
        if _coconut.bool():  #242 (line in Coconut source)
            return _domain(msg).__fmap__(RD_CNAME)  #242 (line in Coconut source)
        if _coconut.bool():  #243 (line in Coconut source)
            return _domain(msg).__fmap__(RD_DNAME)  #243 (line in Coconut source)
        if _coconut.bool():  #244 (line in Coconut source)
            return _domain(msg).__fmap__(RD_PTR)  #244 (line in Coconut source)
        if _coconut.bool():  #245 (line in Coconut source)
            return liftA2(RD_MX, getWord16be, _domain(msg))  #245 (line in Coconut source)
        if _coconut.bool():  #246 (line in Coconut source)
            return _many(_counted()).__fmap__(_coconut_base_compose(b"".join, (RD_TXT, 0, False)))  #246 (line in Coconut source)
        if _coconut.bool():  #247 (line in Coconut source)
            return liftA2(RD_RP, _mailbox(msg), _domain(msg))  #247 (line in Coconut source)
        if _coconut.bool():  #248 (line in Coconut source)
            return _soa(msg)  #248 (line in Coconut source)
        if _coconut.bool():  #249 (line in Coconut source)
            return _srv(msg)  #249 (line in Coconut source)
        if _coconut.bool():  #250 (line in Coconut source)
            return _many(_option()).__fmap__(RD_OPT)  #250 (line in Coconut source)
        if _coconut.bool():  #251 (line in Coconut source)
            return _digest(RD_DS)  #251 (line in Coconut source)
        if _coconut.bool():  #252 (line in Coconut source)
            return _digest(RD_CDS)  #252 (line in Coconut source)
        if _coconut.bool():  #253 (line in Coconut source)
            return _key(RD_DNSKEY)  #253 (line in Coconut source)
        if _coconut.bool():  #254 (line in Coconut source)
            return _key(RD_CDNSKEY)  #254 (line in Coconut source)
        if _coconut.bool():  #255 (line in Coconut source)
            return _tlsa()  #255 (line in Coconut source)
        if _coconut.bool():  #256 (line in Coconut source)
            return _rrsig(msg)  #256 (line in Coconut source)
        if _coconut.bool():  #257 (line in Coconut source)
            return getByteString(size).__fmap__(RD_NULL)  #257 (line in Coconut source)
        if _coconut.bool():  #258 (line in Coconut source)
            return liftA2(RD_NSEC, _domain(msg), _bitmaps)  #258 (line in Coconut source)
        if _coconut.bool():  #259 (line in Coconut source)
            return _nsec3()  #259 (line in Coconut source)
        if _coconut.bool():  #260 (line in Coconut source)
            return _nsec3param()  #260 (line in Coconut source)
        if _coconut.bool():  #261 (line in Coconut source)
            return _caa()  #261 (line in Coconut source)
        return getByteString(size).__fmap__(UnknownRData)  #262 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    @_coconut_match_params('2 msg, tp, size', {"msg": '_Message', "tp": 'TYPE', "size": 'int', "return": 'Get[RData]'})  #235 (line in Coconut source)
    def _rdata(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #235 (line in Coconut source)
        if not _coconut_match_check_2:  #237 (line in Coconut source)
            if _coconut_match_args_len == 3:  #237 (line in Coconut source)
                if _coconut_match_args[1] == A:  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_2 = True  #237 (line in Coconut source)
            if _coconut_match_check_2:  #237 (line in Coconut source)

                return _coconut_tail_call_of(getWord32be.__fmap__)(_coconut_base_compose(IPv4, (RD_A, 0, False)))  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #238 (line in Coconut source)
            if _coconut_match_args_len == 3:  #238 (line in Coconut source)
                if _coconut_match_args[1] == AAAA:  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_2 = True  #238 (line in Coconut source)
            if _coconut_match_check_2:  #238 (line in Coconut source)

                return _coconut_tail_call_of(getByteString(16).__fmap__)(  #238 (line in Coconut source)
                    lambda bs: RD_AAAA(IPv6(int.from_bytes(bs, "big"))))  #239 (line in Coconut source)

        if not _coconut_match_check_2:  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                if _coconut_match_args[1] == NS:  #241 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_2 = True  #241 (line in Coconut source)
            if _coconut_match_check_2:  #241 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #241 (line in Coconut source)

                return _coconut_tail_call_of(_domain(msg).__fmap__)(RD_NS)  #241 (line in Coconut source)

        if not _coconut_match_check_2:  #242 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #242 (line in Coconut source)
                if _coconut_match_args[1] == CNAME:  #242 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #242 (line in Coconut source)
                    if not _coconut_match_kwargs:  #242 (line in Coconut source)
                        _coconut_match_check_2 = True  #242 (line in Coconut source)
            if _coconut_match_check_2:  #242 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #242 (line in Coconut source)

                return _coconut_tail_call_of(_domain(msg).__fmap__)(RD_CNAME)  #242 (line in Coconut source)

        if not _coconut_match_check_2:  #243 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #243 (line in Coconut source)
                if _coconut_match_args[1] == DNAME:  #243 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #243 (line in Coconut source)
                    if not _coconut_match_kwargs:  #243 (line in Coconut source)
                        _coconut_match_check_2 = True  #243 (line in Coconut source)
            if _coconut_match_check_2:  #243 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #243 (line in Coconut source)

                return _coconut_tail_call_of(_domain(msg).__fmap__)(RD_DNAME)  #243 (line in Coconut source)

        if not _coconut_match_check_2:  #244 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #244 (line in Coconut source)
                if _coconut_match_args[1] == PTR:  #244 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #244 (line in Coconut source)
                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                        _coconut_match_check_2 = True  #244 (line in Coconut source)
            if _coconut_match_check_2:  #244 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #244 (line in Coconut source)

                return _coconut_tail_call_of(_domain(msg).__fmap__)(RD_PTR)  #244 (line in Coconut source)

        if not _coconut_match_check_2:  #245 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #245 (line in Coconut source)
                if _coconut_match_args[1] == MX:  #245 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #245 (line in Coconut source)
                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                        _coconut_match_check_2 = True  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #245 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(RD_MX, getWord16be, _domain(msg))  #245 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            if _coconut_match_args_len == 3:  #246 (line in Coconut source)
                if _coconut_match_args[1] == TXT:  #246 (line in Coconut source)
                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                        _coconut_match_check_2 = True  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)

                return _coconut_tail_call_of(_many(_counted()).__fmap__)(_coconut_base_compose(b"".join, (RD_TXT, 0, False)))  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #247 (line in Coconut source)
                if _coconut_match_args[1] == RP:  #247 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #247 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(RD_RP, _mailbox(msg), _domain(msg))  #247 (line in Coconut source)

        if not _coconut_match_check_2:  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                if _coconut_match_args[1] == SOA:  #248 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_2 = True  #248 (line in Coconut source)
            if _coconut_match_check_2:  #248 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #248 (line in Coconut source)

                return _coconut_tail_call_of(_soa)(msg)  #248 (line in Coconut source)

        if not _coconut_match_check_2:  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #249 (line in Coconut source)
                if _coconut_match_args[1] == SRV:  #249 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #249 (line in Coconut source)
                    if not _coconut_match_kwargs:  #249 (line in Coconut source)
                        _coconut_match_check_2 = True  #249 (line in Coconut source)
            if _coconut_match_check_2:  #249 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #249 (line in Coconut source)

                return _coconut_tail_call_of(_srv)(msg)  #249 (line in Coconut source)

        if not _coconut_match_check_2:  #250 (line in Coconut source)
            if _coconut_match_args_len == 3:  #250 (line in Coconut source)
                if _coconut_match_args[1] == OPT:  #250 (line in Coconut source)
                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                        _coconut_match_check_2 = True  #250 (line in Coconut source)
            if _coconut_match_check_2:  #250 (line in Coconut source)

                return _coconut_tail_call_of(_many(_option()).__fmap__)(RD_OPT)  #250 (line in Coconut source)

        if not _coconut_match_check_2:  #251 (line in Coconut source)
            if _coconut_match_args_len == 3:  #251 (line in Coconut source)
                if _coconut_match_args[1] == DS:  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)

                return _coconut_tail_call_of(_digest)(RD_DS)  #251 (line in Coconut source)

        if not _coconut_match_check_2:  #252 (line in Coconut source)
            if _coconut_match_args_len == 3:  #252 (line in Coconut source)
                if _coconut_match_args[1] == CDS:  #252 (line in Coconut source)
                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                        _coconut_match_check_2 = True  #252 (line in Coconut source)
            if _coconut_match_check_2:  #252 (line in Coconut source)

                return _coconut_tail_call_of(_digest)(RD_CDS)  #252 (line in Coconut source)

        if not _coconut_match_check_2:  #253 (line in Coconut source)
            if _coconut_match_args_len == 3:  #253 (line in Coconut source)
                if _coconut_match_args[1] == DNSKEY:  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_2 = True  #253 (line in Coconut source)
            if _coconut_match_check_2:  #253 (line in Coconut source)

                return _coconut_tail_call_of(_key)(RD_DNSKEY)  #253 (line in Coconut source)

        if not _coconut_match_check_2:  #254 (line in Coconut source)
            if _coconut_match_args_len == 3:  #254 (line in Coconut source)
                if _coconut_match_args[1] == CDNSKEY:  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_2 = True  #254 (line in Coconut source)
            if _coconut_match_check_2:  #254 (line in Coconut source)

                return _coconut_tail_call_of(_key)(RD_CDNSKEY)  #254 (line in Coconut source)

        if not _coconut_match_check_2:  #255 (line in Coconut source)
            if _coconut_match_args_len == 3:  #255 (line in Coconut source)
                if _coconut_match_args[1] == TLSA:  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_2 = True  #255 (line in Coconut source)
            if _coconut_match_check_2:  #255 (line in Coconut source)

                return _coconut_tail_call_of(_tlsa)()  #255 (line in Coconut source)

        if not _coconut_match_check_2:  #256 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #256 (line in Coconut source)
                if _coconut_match_args[1] == RRSIG:  #256 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_2 = True  #256 (line in Coconut source)
            if _coconut_match_check_2:  #256 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #256 (line in Coconut source)

                return _coconut_tail_call_of(_rrsig)(msg)  #256 (line in Coconut source)

        if not _coconut_match_check_2:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                if _coconut_match_args[1] == NULL:  #257 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #257 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_17  #257 (line in Coconut source)
                    if not _coconut_match_kwargs:  #257 (line in Coconut source)
                        _coconut_match_check_2 = True  #257 (line in Coconut source)
            if _coconut_match_check_2:  #257 (line in Coconut source)
                size = _coconut_match_set_name_size  #257 (line in Coconut source)

                return _coconut_tail_call_of(getByteString(size).__fmap__)(RD_NULL)  #257 (line in Coconut source)

        if not _coconut_match_check_2:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                if _coconut_match_args[1] == NSEC:  #258 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[0]  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_match_check_2:  #258 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #258 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(RD_NSEC, _domain(msg), _bitmaps)  #258 (line in Coconut source)

        if not _coconut_match_check_2:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 3:  #259 (line in Coconut source)
                if _coconut_match_args[1] == NSEC3:  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_2 = True  #259 (line in Coconut source)
            if _coconut_match_check_2:  #259 (line in Coconut source)

                return _coconut_tail_call_of(_nsec3)()  #259 (line in Coconut source)

        if not _coconut_match_check_2:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 3:  #260 (line in Coconut source)
                if _coconut_match_args[1] == NSEC3PARAM:  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_2 = True  #260 (line in Coconut source)
            if _coconut_match_check_2:  #260 (line in Coconut source)

                return _coconut_tail_call_of(_nsec3param)()  #260 (line in Coconut source)

        if not _coconut_match_check_2:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 3:  #261 (line in Coconut source)
                if _coconut_match_args[1] == CAA:  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_2 = True  #261 (line in Coconut source)
            if _coconut_match_check_2:  #261 (line in Coconut source)

                return _coconut_tail_call_of(_caa)()  #261 (line in Coconut source)

        if not _coconut_match_check_2:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #262 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_18  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_2 = True  #262 (line in Coconut source)
            if _coconut_match_check_2:  #262 (line in Coconut source)
                size = _coconut_match_set_name_size  #262 (line in Coconut source)

                return _coconut_tail_call_of(getByteString(size).__fmap__)(UnknownRData)  #262 (line in Coconut source)



        if _coconut_match_check_2 is False:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rdata', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)




@do  #265 (line in Coconut source)
@_coconut_lazy_annotated  #266 (line in Coconut source)
async def _soa(msg: _Message) -> Get[RData]:  #266 (line in Coconut source)
    mname = await _domain(msg)  #267 (line in Coconut source)
    rname = await _mailbox(msg)  #268 (line in Coconut source)
    times = await replicateM(5, getWord32be)  #269 (line in Coconut source)
    return Get.__pure__(RD_SOA(mname, rname, *times))  #270 (line in Coconut source)



@do  #273 (line in Coconut source)
@_coconut_lazy_annotated  #274 (line in Coconut source)
async def _srv(msg: _Message) -> Get[RData]:  #274 (line in Coconut source)
    priority, weight, port = await replicateM(3, getWord16be)  #275 (line in Coconut source)
    return _domain(msg).__fmap__(_coconut_partial(RD_SRV, priority, weight, port))  #276 (line in Coconut source)



@do  #279 (line in Coconut source)
@_coconut_lazy_annotated  #280 (line in Coconut source)
async def _digest(con: _coconut.typing.Callable[[int, int, int, bytes], RData]) -> Get[RData]:  #280 (line in Coconut source)
    tag = await getWord16be  #281 (line in Coconut source)
    algorithm, kind = await replicateM(2, getWord8)  #282 (line in Coconut source)
    return getRemainingLazyByteString.__fmap__(_coconut_partial(con, tag, algorithm, kind))  #283 (line in Coconut source)



@do  #286 (line in Coconut source)
@_coconut_lazy_annotated  #287 (line in Coconut source)
async def _key(con: _coconut.typing.Callable[[int, int, int, bytes], RData]) -> Get[RData]:  #287 (line in Coconut source)
    flags = await getWord16be  #288 (line in Coconut source)
    protocol, algorithm = await replicateM(2, getWord8)  #289 (line in Coconut source)
    return getRemainingLazyByteString.__fmap__(_coconut_partial(con, flags, protocol, algorithm))  #290 (line in Coconut source)



@do  #293 (line in Coconut source)
@_coconut_lazy_annotated  #294 (line in Coconut source)
async def _tlsa() -> Get[RData]:  #294 (line in Coconut source)
    usage, selector, matching = await replicateM(3, getWord8)  #295 (line in Coconut source)
    return getRemainingLazyByteString.__fmap__(_coconut_partial(RD_TLSA, usage, selector, matching))  #296 (line in Coconut source)



@do  #299 (line in Coconut source)
@_coconut_lazy_annotated  #300 (line in Coconut source)
async def _rrsig(msg: _Message) -> Get[RData]:  #300 (line in Coconut source)
    tp = await _type  #301 (line in Coconut source)
    algorithm, labels = await replicateM(2, getWord8)  #302 (line in Coconut source)
    ttl, expiration, inception = await replicateM(3, getWord32be)  #303 (line in Coconut source)
    tag = await getWord16be  #304 (line in Coconut source)
    zone = await _domain(msg)  #305 (line in Coconut source)
    signature = await getRemainingLazyByteString  #306 (line in Coconut source)
    return Get.__pure__(  #307 (line in Coconut source)
        RD_RRSIG(  #308 (line in Coconut source)
            RDREP_RRSIG(  #309 (line in Coconut source)
                tp,  #310 (line in Coconut source)
                algorithm,  #311 (line in Coconut source)
                labels,  #312 (line in Coconut source)
                ttl,  #313 (line in Coconut source)
                dnsTime(expiration, msg.now),  #314 (line in Coconut source)
                dnsTime(inception, msg.now),  #315 (line in Coconut source)
                tag,  #316 (line in Coconut source)
                zone,  #317 (line in Coconut source)
                signature)))  #318 (line in Coconut source)



@do  #324 (line in Coconut source)
@_coconut_lazy_annotated  #325 (line in Coconut source)
async def _nsec3() -> Get[RData]:  #325 (line in Coconut source)
    algorithm, flags = await replicateM(2, getWord8)  #326 (line in Coconut source)
    iterations = await getWord16be  #327 (line in Coconut source)
    salt = await _counted()  #328 (line in Coconut source)
    name = await _counted()  #329 (line in Coconut source)
    return _bitmaps.__fmap__(_coconut_partial(RD_NSEC3, algorithm, flags, iterations, salt, name))  #330 (line in Coconut source)



@do  #333 (line in Coconut source)
@_coconut_lazy_annotated  #334 (line in Coconut source)
async def _nsec3param() -> Get[RData]:  #334 (line in Coconut source)
    algorithm, flags = await replicateM(2, getWord8)  #335 (line in Coconut source)
    iterations = await getWord16be  #336 (line in Coconut source)
    return _counted().__fmap__(_coconut_partial(RD_NSEC3PARAM, algorithm, flags, iterations))  #337 (line in Coconut source)



@do  #340 (line in Coconut source)
@_coconut_lazy_annotated  #341 (line in Coconut source)
async def _caa() -> Get[RData]:  #341 (line in Coconut source)
    flags = await getWord8  #342 (line in Coconut source)
    tag = await _counted()  #343 (line in Coconut source)
    return getRemainingLazyByteString.__fmap__(_coconut_partial(RD_CAA, flags, mk(tag)))  #344 (line in Coconut source)



@do  #347 (line in Coconut source)
@_coconut_lazy_annotated  #348 (line in Coconut source)
async def _bitmap() -> Get[T.List[TYPE]]:  #348 (line in Coconut source)
    """The types in one window of 256, each of which is a bit."""  #349 (line in Coconut source)
    window = await getWord8  #350 (line in Coconut source)
    size = await getWord8  #351 (line in Coconut source)
    bits = (  #352 (line in Coconut source)
        await _failed(f"NSEC bitmap block too long: {size}")  #353 (line in Coconut source)
        if size > 32  #354 (line in Coconut source)
        else await getByteString(size))  #355 (line in Coconut source)
    return Get.__pure__([  #357 (line in Coconut source)
            TYPE(window << 8 | 8 * i + j)  #359 (line in Coconut source)
            for i, byte in enumerate(bits)  #360 (line in Coconut source)
            for j in range(8)  #361 (line in Coconut source)
            if byte >> 7 - j & 1])  #362 (line in Coconut source)



_bitmaps: Get[T.List[TYPE]] = _many(_bitmap()).__fmap__(  #367 (line in Coconut source)
    _coconut_base_compose(flatten, (list, 0, False)))  #368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #367 (line in Coconut source)


@do  #372 (line in Coconut source)
@_coconut_lazy_annotated  #373 (line in Coconut source)
async def _option() -> Get[OData]:  #373 (line in Coconut source)
    code = await getWord16be  #374 (line in Coconut source)
    size = await getWord16be  #375 (line in Coconut source)
    value = await getByteString(size)  #376 (line in Coconut source)
    if code == ClientSubnet.fromOptCode and size < 4:  #377 (line in Coconut source)
        return _failed("malformed or truncated input")  #378 (line in Coconut source)
    return Get.__pure__(_known_option(OptCode(code), value))  #379 (line in Coconut source)



if TYPE_CHECKING:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def _known_option(code: OptCode, value: bytes) -> OData:  #382 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, OptCode, 'OptCode', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
        if _coconut.bool():  #384 (line in Coconut source)
            return OD_NSID(value)  #384 (line in Coconut source)
        if _coconut.bool():  #385 (line in Coconut source)
            return OD_DAU(list(value))  #385 (line in Coconut source)
        if _coconut.bool():  #386 (line in Coconut source)
            return OD_DHU(list(value))  #386 (line in Coconut source)
        if _coconut.bool():  #387 (line in Coconut source)
            return OD_N3U(list(value))  #387 (line in Coconut source)
        if _coconut.bool():  #388 (line in Coconut source)
            return _subnet(  #388 (line in Coconut source)
                int.from_bytes(value[:2], "big"), value[2], value[3], value[4:])  #389 (line in Coconut source)
        if _coconut.isinstance(code, OptCode):  #391 (line in Coconut source)
            _coconut_case_code_0 = _coconut.data_fields_tuple(_coconut.fields_of(OptCode)(code))[0]  #391 (line in Coconut source)
            return UnknownOData(_coconut_case_code_0, value)  #391 (line in Coconut source)


        raise _coconut.NotImplementedError  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    @_coconut_match_params('1 code, value', {"code": 'OptCode', "value": 'bytes', "return": 'OData'})  #382 (line in Coconut source)
    def _known_option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #382 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #382 (line in Coconut source)
        if not _coconut_match_check_3:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                if _coconut_match_args[0] == NSID:  #384 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #384 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_19  #384 (line in Coconut source)
                    if not _coconut_match_kwargs:  #384 (line in Coconut source)
                        _coconut_match_check_3 = True  #384 (line in Coconut source)
            if _coconut_match_check_3:  #384 (line in Coconut source)
                value = _coconut_match_set_name_value  #384 (line in Coconut source)

                return _coconut_tail_call_of(OD_NSID)(value)  #384 (line in Coconut source)

        if not _coconut_match_check_3:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                if _coconut_match_args[0] == DAU:  #385 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #385 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_20  #385 (line in Coconut source)
                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                        _coconut_match_check_3 = True  #385 (line in Coconut source)
            if _coconut_match_check_3:  #385 (line in Coconut source)
                value = _coconut_match_set_name_value  #385 (line in Coconut source)

                return _coconut_tail_call_of(OD_DAU)(list(value))  #385 (line in Coconut source)

        if not _coconut_match_check_3:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                if _coconut_match_args[0] == DHU:  #386 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #386 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_21  #386 (line in Coconut source)
                    if not _coconut_match_kwargs:  #386 (line in Coconut source)
                        _coconut_match_check_3 = True  #386 (line in Coconut source)
            if _coconut_match_check_3:  #386 (line in Coconut source)
                value = _coconut_match_set_name_value  #386 (line in Coconut source)

                return _coconut_tail_call_of(OD_DHU)(list(value))  #386 (line in Coconut source)

        if not _coconut_match_check_3:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                if _coconut_match_args[0] == N3U:  #387 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #387 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_22  #387 (line in Coconut source)
                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                        _coconut_match_check_3 = True  #387 (line in Coconut source)
            if _coconut_match_check_3:  #387 (line in Coconut source)
                value = _coconut_match_set_name_value  #387 (line in Coconut source)

                return _coconut_tail_call_of(OD_N3U)(list(value))  #387 (line in Coconut source)

        if not _coconut_match_check_3:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                if _coconut_match_args[0] == ClientSubnet:  #388 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #388 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_23  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_3 = True  #388 (line in Coconut source)
            if _coconut_match_check_3:  #388 (line in Coconut source)
                value = _coconut_match_set_name_value  #388 (line in Coconut source)

                return _coconut_tail_call_of(_subnet)(  #388 (line in Coconut source)
                    int.from_bytes(value[:2], "big"), value[2], value[3], value[4:])  #389 (line in Coconut source)

        if not _coconut_match_check_3:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #391 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, OptCode if TYPE_CHECKING or _coconut_type(OptCode) is _coconut_type else _coconut_checkable(OptCode)):  #391 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, OptCode, 'OptCode', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_25  #391 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #391 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_26[0]  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_3 = True  #391 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #391 (line in Coconut source)
                        _coconut_match_check_3 = None  #391 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, OptCode, 'OptCode', 1, ())  #391 (line in Coconut source)
            if _coconut_match_check_3:  #391 (line in Coconut source)
                code = _coconut_match_set_name_code  #391 (line in Coconut source)
                value = _coconut_match_set_name_value  #391 (line in Coconut source)

                return _coconut_tail_call_of(UnknownOData)(code, value)  #391 (line in Coconut source)



        if not _coconut_match_check_3:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _known_option', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #382 (line in Coconut source)




@_coconut_tco  #394 (line in Coconut source)
def _subnet(family: int, src: int, scp: int, address: bytes) -> OData:  #394 (line in Coconut source)
    """A subnet, if it's as it should be."""  #395 (line in Coconut source)
    kind: T.Any = {1: IPv4, 2: IPv6}.get(family)  #396 (line in Coconut source)
    size = {1: 4, 2: 16}.get(family, 0)  #397 (line in Coconut source)
    if kind is None or len(address) != (src + 7) // 8 or max(src, scp) > size * 8:  #398 (line in Coconut source)
        return _coconut_tail_call_of(OD_ECSgeneric)(family, src, scp, address)  #399 (line in Coconut source)
    ip = kind(int.from_bytes(address.ljust(size, b"\0"), "big"))  #400 (line in Coconut source)
    if makeAddrRange(ip, src).addr == ip:  #403 (line in Coconut source)
        return _coconut_tail_call_of(OD_ClientSubnet)(src, scp, ip)  #402 (line in Coconut source)
    return _coconut_tail_call_of(OD_ECSgeneric)(family, src, scp, address)  #404 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subnet)  #394 (line in Coconut source)


_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #411 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def _run(p: Get[_coconut_typevar_X_3], raw: bytes) -> Either[DNSError, (_coconut.typing.Tuple[_coconut_typevar_X_3, bytes])]:  #411 (line in Coconut source)
    """What's decoded, and the rest of the input."""  #412 (line in Coconut source)
    _coconut_case_match_to_1 = runGetOrFail(p, raw)  #413 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #414 (line in Coconut source)
    if TYPE_CHECKING:  #414 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #414 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #414 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #414 (line in Coconut source)
        rest = _coconut.unmatched  #414 (line in Coconut source)
        x = _coconut.unmatched  #414 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #414 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #414 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_temp_27[0]  #414 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 3):  #414 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_28[0]  #414 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28[2]  #414 (line in Coconut source)
                _coconut_case_match_check_1 = True  #414 (line in Coconut source)
    if _coconut_case_match_check_1:  #414 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #414 (line in Coconut source)
        x = _coconut_match_set_name_x  #414 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #414 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((rest, _, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #414 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #414 (line in Coconut source)
        return _coconut_tail_call_of(Right)((x, rest))  #414 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #415 (line in Coconut source)
        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #415 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #415 (line in Coconut source)
            message = _coconut.unmatched  #415 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #415 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #415 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_temp_29[0]  #415 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 3):  #415 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_30[2]  #415 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #415 (line in Coconut source)
        if _coconut_case_match_check_1:  #415 (line in Coconut source)
            message = _coconut_match_set_name_message  #415 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #415 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((_, _, message))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #415 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #415 (line in Coconut source)
            return _coconut_tail_call_of(Left)(DecodeError(message))  #415 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #413 (line in Coconut source)
        if TYPE_CHECKING:  #413 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #413 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #413 (line in Coconut source)
                _coconut.match_already_handled()  #413 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #413 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #413 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_1))[0]  #413 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #413 (line in Coconut source)
                    _coconut.match_already_handled()  #413 (line in Coconut source)
                else:  #413 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #413 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #413 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #413 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #413 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_1))[0]  #413 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #413 (line in Coconut source)
                    _coconut.match_already_handled()  #413 (line in Coconut source)
                else:  #413 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #413 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #413 (line in Coconut source)
            else:  #413 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #413 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #413 (line in Coconut source)

    raise _coconut_MatchError('match runGetOrFail(p, raw):', _coconut_case_match_to_1)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #411 (line in Coconut source)


_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #423 (line in Coconut source)
def _run_message(  #418 (line in Coconut source)
    p: _coconut.typing.Callable[[_Message], Get[_coconut_typevar_X_4]],  #419 (line in Coconut source)
    raw: bytes,  #420 (line in Coconut source)
    now: int=_MIDDLE  #421 (line in Coconut source)
    ) -> Either[DNSError, _coconut_typevar_X_4]:  #422 (line in Coconut source)
    return _coconut_tail_call_of(_run(p(_Message(raw, now)), raw).__fmap__)(_coconut.operator.itemgetter((0)))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_message)  #418 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def decodeAt(now: int, raw: bytes) -> Either[DNSError, DNSMessage]:  #426 (line in Coconut source)
    """
    decodeAt :: Int64 -> ByteString -> Either DNSError DNSMessage
    -- at a time, in seconds since 1970
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_run_message)(_coconut_base_compose(_response, (_coconut_partial(isolate, len(raw)), 0, False)), raw, now)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAt)  #426 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def decode(raw: bytes) -> Either[DNSError, DNSMessage]:  #434 (line in Coconut source)
    """
    decode :: ByteString -> Either DNSError DNSMessage
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(decodeAt)(_MIDDLE, raw)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #434 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def decodeManyAt(  #441 (line in Coconut source)
    now: int,  #442 (line in Coconut source)
    raw: bytes  #443 (line in Coconut source)
    ) -> Either[DNSError, (_coconut.typing.Tuple[T.List[DNSMessage], bytes])]:  #444 (line in Coconut source)
    """
    decodeManyAt :: Int64 -> ByteString -> Either DNSError ([DNSMessage], ByteString)
    -- each with its length in two bytes before it, as they're sent over TCP, and the
    --  start of one that isn't all there
    """  #449 (line in Coconut source)
    messages, rest = _split_messages(raw)  #450 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf(mapM(_coconut_partial(decodeAt, now), messages), Right(())).__fmap__)(  #451 (line in Coconut source)
        lambda decoded: (list(decoded), rest))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeManyAt)  #441 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _split_messages(raw: bytes, found: T.Tuple[bytes, ...]=()) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[bytes], bytes]):  #456 (line in Coconut source)
    while True:  #456 (line in Coconut source)
        end = 2 + int.from_bytes(raw[:2], "big")  #457 (line in Coconut source)
        if len(raw) < end:  #460 (line in Coconut source)
            return (found, raw)  #460 (line in Coconut source)
        try:  #461 (line in Coconut source)
            _coconut_tre_check_0 = _split_messages is _coconut_recursive_func_0  #461 (line in Coconut source)
        except _coconut.NameError:  #461 (line in Coconut source)
            _coconut_tre_check_0 = False  #461 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #461 (line in Coconut source)
            (raw, found,) = (raw[end:], (*found, raw[2:end]),)  #461 (line in Coconut source)
            continue  #461 (line in Coconut source)
        else:  #461 (line in Coconut source)
            return _coconut_tail_call_of(_split_messages)(raw[end:], (*found, raw[2:end]))  #461 (line in Coconut source)
        return None  #456 (line in Coconut source)


_coconut_recursive_func_0 = _split_messages  #456 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_messages)  #456 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def decodeMany(raw: bytes) -> Either[DNSError, (_coconut.typing.Tuple[T.List[DNSMessage], bytes])]:  #465 (line in Coconut source)
    """
    decodeMany :: ByteString -> Either DNSError ([DNSMessage], ByteString)
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(decodeManyAt)(_MIDDLE, raw)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeMany)  #465 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def decodeDNSFlags(raw: bytes) -> Either[DNSError, DNSFlags]:  #472 (line in Coconut source)
    """decodeDNSFlags :: ByteString -> Either DNSError DNSFlags"""  #473 (line in Coconut source)
    return _coconut_tail_call_of(_run_message)(const(_flags), raw)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeDNSFlags)  #472 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def decodeDNSHeader(raw: bytes) -> Either[DNSError, DNSHeader]:  #477 (line in Coconut source)
    """decodeDNSHeader :: ByteString -> Either DNSError DNSHeader"""  #478 (line in Coconut source)
    return _coconut_tail_call_of(_run_message)(const(_header), raw)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeDNSHeader)  #477 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def decodeDomain(raw: bytes) -> Either[DNSError, Domain]:  #482 (line in Coconut source)
    """decodeDomain :: ByteString -> Either DNSError Domain"""  #483 (line in Coconut source)
    return _coconut_tail_call_of(_run_message)(_domain, raw)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeDomain)  #482 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def decodeMailbox(raw: bytes) -> Either[DNSError, Mailbox]:  #487 (line in Coconut source)
    """decodeMailbox :: ByteString -> Either DNSError Mailbox"""  #488 (line in Coconut source)
    return _coconut_tail_call_of(_run_message)(_mailbox, raw)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeMailbox)  #487 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def decodeResourceRecord(raw: bytes) -> Either[DNSError, ResourceRecord]:  #492 (line in Coconut source)
    """decodeResourceRecord :: ByteString -> Either DNSError ResourceRecord"""  #493 (line in Coconut source)
    return _coconut_tail_call_of(_run_message)(_record, raw)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeResourceRecord)  #492 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def decodeResourceRecordAt(now: int, raw: bytes) -> Either[DNSError, ResourceRecord]:  #497 (line in Coconut source)
    """decodeResourceRecordAt :: Int64 -> ByteString -> Either DNSError ResourceRecord"""  #498 (line in Coconut source)
    return _coconut_tail_call_of(_run_message)(_record, raw, now)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeResourceRecordAt)  #497 (line in Coconut source)


__all__ = [  #502 (line in Coconut source)
    "decodeAt",  #503 (line in Coconut source)
    "decode",  #504 (line in Coconut source)
    "decodeManyAt",  #505 (line in Coconut source)
    "decodeMany",  #506 (line in Coconut source)
    "decodeDNSFlags",  #507 (line in Coconut source)
    "decodeDNSHeader",  #508 (line in Coconut source)
    "decodeDomain",  #509 (line in Coconut source)
    "decodeMailbox",  #510 (line in Coconut source)
    "decodeResourceRecord",  #511 (line in Coconut source)
    "decodeResourceRecordAt"]  #512 (line in Coconut source)
