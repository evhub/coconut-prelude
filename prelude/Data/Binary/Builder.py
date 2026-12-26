#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x88cc4320

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Binary/Builder.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Binary.Builder: Data.ByteString.Builder, with the names that the binary
package uses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from prelude.base.classes import mappend  #6 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import charUtf8  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import int16BE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import int16LE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import int32BE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import int32LE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import int64BE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import int64LE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import stringUtf8  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import word16BE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import word16LE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import word32BE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import word32LE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import word64BE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import word64LE  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import word8  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import flush  #27 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import int16Host  #27 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import int32Host  #27 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import int64Host  #27 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import word16Host  #27 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import word32Host  #27 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import word64Host  #27 (line in Coconut source)


#: empty :: Builder
empty: Builder = byteString(b"")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)

singleton = word8  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def append(a: Builder, b: Builder) -> Builder:  #44 (line in Coconut source)
    """
    append :: Builder -> Builder -> Builder
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((mappend))(a, b)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #44 (line in Coconut source)


fromByteString = byteString  #51 (line in Coconut source)
fromLazyByteString = byteString  #52 (line in Coconut source)
fromShortByteString = byteString  #53 (line in Coconut source)

putWord16be = word16BE  #55 (line in Coconut source)
putWord32be = word32BE  #56 (line in Coconut source)
putWord64be = word64BE  #57 (line in Coconut source)
putInt16be = int16BE  #58 (line in Coconut source)
putInt32be = int32BE  #59 (line in Coconut source)
putInt64be = int64BE  #60 (line in Coconut source)
putWord16le = word16LE  #61 (line in Coconut source)
putWord32le = word32LE  #62 (line in Coconut source)
putWord64le = word64LE  #63 (line in Coconut source)
putInt16le = int16LE  #64 (line in Coconut source)
putInt32le = int32LE  #65 (line in Coconut source)
putInt64le = int64LE  #66 (line in Coconut source)
putWord16host = word16Host  #67 (line in Coconut source)
putWord32host = word32Host  #68 (line in Coconut source)
putWord64host = word64Host  #69 (line in Coconut source)
putInt16host = int16Host  #70 (line in Coconut source)
putInt32host = int32Host  #71 (line in Coconut source)
putInt64host = int64Host  #72 (line in Coconut source)
putWordhost = word64Host  #73 (line in Coconut source)
putInthost = int64Host  #74 (line in Coconut source)
putCharUtf8 = charUtf8  #75 (line in Coconut source)
putStringUtf8 = stringUtf8  #76 (line in Coconut source)


__all__ = [  #79 (line in Coconut source)
    "Builder",  #80 (line in Coconut source)
    "toLazyByteString",  #81 (line in Coconut source)
    "empty",  #82 (line in Coconut source)
    "singleton",  #83 (line in Coconut source)
    "append",  #84 (line in Coconut source)
    "fromByteString",  #85 (line in Coconut source)
    "fromLazyByteString",  #86 (line in Coconut source)
    "fromShortByteString",  #87 (line in Coconut source)
    "flush",  #88 (line in Coconut source)
    "putWord16be",  #89 (line in Coconut source)
    "putWord32be",  #90 (line in Coconut source)
    "putWord64be",  #91 (line in Coconut source)
    "putInt16be",  #92 (line in Coconut source)
    "putInt32be",  #93 (line in Coconut source)
    "putInt64be",  #94 (line in Coconut source)
    "putWord16le",  #95 (line in Coconut source)
    "putWord32le",  #96 (line in Coconut source)
    "putWord64le",  #97 (line in Coconut source)
    "putInt16le",  #98 (line in Coconut source)
    "putInt32le",  #99 (line in Coconut source)
    "putInt64le",  #100 (line in Coconut source)
    "putWord16host",  #101 (line in Coconut source)
    "putWord32host",  #102 (line in Coconut source)
    "putWord64host",  #103 (line in Coconut source)
    "putInt16host",  #104 (line in Coconut source)
    "putInt32host",  #105 (line in Coconut source)
    "putInt64host",  #106 (line in Coconut source)
    "putWordhost",  #107 (line in Coconut source)
    "putInthost",  #108 (line in Coconut source)
    "putCharUtf8",  #109 (line in Coconut source)
    "putStringUtf8"]  #110 (line in Coconut source)
