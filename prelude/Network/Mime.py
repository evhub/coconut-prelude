#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x33ef1e1b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Network/Mime.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Mime (the mime-types package): what type of thing a file is, going by
its name. The types are the ones that Python's mimetypes module knows.

    defaultMimeLookup("a.html") == b"text/html"
    fileNameExtensions("foo.tar.gz") == ["tar.gz", "gz"]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import mimetypes as _mimetypes  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)


#: type MimeType = ByteString
if TYPE_CHECKING:  #14 (line in Coconut source)
    MimeType = _coconut.TypeAliasType("MimeType", 'bytes')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    MimeType = _coconut_type_alias('MimeType', 'bytes', _coconut.globals())  #14 (line in Coconut source)

#: type Extension = Text
if TYPE_CHECKING:  #16 (line in Coconut source)
    Extension = _coconut.TypeAliasType("Extension", 'str')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Extension = _coconut_type_alias('Extension', 'str', _coconut.globals())  #16 (line in Coconut source)

#: type FileName = Text
if TYPE_CHECKING:  #18 (line in Coconut source)
    FileName = _coconut.TypeAliasType("FileName", 'str')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    FileName = _coconut_type_alias('FileName', 'str', _coconut.globals())  #18 (line in Coconut source)

#: type MimeMap = Map Extension MimeType
if TYPE_CHECKING:  #20 (line in Coconut source)
    MimeMap = _coconut.TypeAliasType("MimeMap", 'T.Mapping[Extension, MimeType]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    MimeMap = _coconut_type_alias('MimeMap', 'T.Mapping[Extension, MimeType]', _coconut.globals())  #20 (line in Coconut source)


# (the types that every version of Python agrees on, rather than whatever the system says)
_TYPES = _mimetypes.MimeTypes(filenames=()).types_map[True]  #23 (line in Coconut source)

#: defaultMimeMap :: MimeMap
defaultMimeMap: MimeMap = frozendict({**{  #26 (line in Coconut source)
        extension.lstrip("."): mime_type.encode()  #28 (line in Coconut source)
        for extension, mime_type in _TYPES.items()},  #29 (line in Coconut source)
    # (what's compressed is what the last extension says, as a whole)
    "gz": b"application/x-gzip",  #32 (line in Coconut source)
    "tgz": b"application/x-tgz",  #33 (line in Coconut source)
    "tar.gz": b"application/x-tgz",  #34 (line in Coconut source)
    "bz2": b"application/x-bzip",  #35 (line in Coconut source)
    "tbz": b"application/x-bzip-compressed-tar",  #36 (line in Coconut source)
    "tar.bz2": b"application/x-bzip-compressed-tar",  #37 (line in Coconut source)
    "xz": b"application/x-xz",  #38 (line in Coconut source)
    "zst": b"application/zstd",  #39 (line in Coconut source)
    "md": b"text/markdown",  #40 (line in Coconut source)
    "woff": b"application/font-woff",  #41 (line in Coconut source)
    "woff2": b"font/woff2",  #42 (line in Coconut source)
    "webp": b"image/webp",  #43 (line in Coconut source)
    "yaml": b"text/yaml",  #44 (line in Coconut source)
    "yml": b"text/yaml"})  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)

#: defaultMimeType :: MimeType
#: -- for anything unknown
defaultMimeType: MimeType = b"application/octet-stream"  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


def fileNameExtensions(name: FileName) -> _coconut.typing.Sequence[Extension]:  #53 (line in Coconut source)
    """
    fileNameExtensions :: FileName -> [Extension]
    -- longest first
    """  #57 (line in Coconut source)
    _coconut_where_parts_0 = name.split(".")  #59 (line in Coconut source)


    return [".".join(_coconut_where_parts_0[i:]) for i in range(1, len(_coconut_where_parts_0))]  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileNameExtensions)  #53 (line in Coconut source)


def mimeByExt(types: MimeMap, default: MimeType, name: FileName) -> MimeType:  #62 (line in Coconut source)
    """
    mimeByExt :: MimeMap -> MimeType -> FileName -> MimeType
    -- by the longest of its extensions that has a type
    """  #66 (line in Coconut source)
    return next((  #67 (line in Coconut source)
            types[extension]  #69 (line in Coconut source)
            for extension in map(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), fileNameExtensions(name))  #70 (line in Coconut source)
            if extension in types),  #71 (line in Coconut source)
        default)  #73 (line in Coconut source)


#: defaultMimeLookup :: FileName -> MimeType
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mimeByExt)  #62 (line in Coconut source)


defaultMimeLookup: _coconut.typing.Callable[[FileName], MimeType] = _coconut_partial(mimeByExt, defaultMimeMap, defaultMimeType)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


__all__ = [  #81 (line in Coconut source)
    "MimeType",  #82 (line in Coconut source)
    "Extension",  #83 (line in Coconut source)
    "FileName",  #84 (line in Coconut source)
    "MimeMap",  #85 (line in Coconut source)
    "defaultMimeMap",  #86 (line in Coconut source)
    "defaultMimeType",  #87 (line in Coconut source)
    "fileNameExtensions",  #88 (line in Coconut source)
    "mimeByExt",  #89 (line in Coconut source)
    "defaultMimeLookup"]  #90 (line in Coconut source)
