#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc0aed868

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Language/LSP/Protocol/Types/Uri.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Types.Uri: the names of documents, and the files that
they are.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



import re  #6 (line in Coconut source)
import sys  #7 (line in Coconut source)


from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24_U3e  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Aeson import String  #14 (line in Coconut source)
from prelude.Data.Aeson import Value  #14 (line in Coconut source)
from prelude.Data.Aeson import withText  #14 (line in Coconut source)
from prelude.Network.URI import URI  #15 (line in Coconut source)
from prelude.Network.URI import URIAuth  #15 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #15 (line in Coconut source)
from prelude.Network.URI import isUnescapedInURI  #15 (line in Coconut source)
from prelude.Network.URI import isUnreserved  #15 (line in Coconut source)
from prelude.Network.URI import parseURI  #15 (line in Coconut source)
from prelude.Network.URI import unEscapeString  #15 (line in Coconut source)
from prelude.System.FilePath import normalise  #24 (line in Coconut source)


@deriving(Ord, Read)  #27 (line in Coconut source)
class Uri(_coconut.NamedTuple("Uri", [("getUri", 'str')])):  #28 (line in Coconut source)
    """
    newtype Uri = Uri {getUri :: Text}
    """  #31 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('getUri',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        getUri: str  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUri,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __toJSON__(self) -> Value:  #33 (line in Coconut source)
        return _coconut_tail_call_of(String)(self.getUri)  #33 (line in Coconut source)


    def __toJSONKey__(self) -> str:  #35 (line in Coconut source)
        return self.getUri  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Uri]:  #38 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Uri", _coconut_base_compose(Uri, (Right, 0, False)), v)  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __fromJSONKey__(key: str) -> Uri:  #41 (line in Coconut source)
        return _coconut_tail_call_of(Uri)(key)  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUri',))  #41 (line in Coconut source)

@deriving(Ord, Read)  #44 (line in Coconut source)
class NormalizedUri(_coconut.NamedTuple("NormalizedUri", [("getNormalizedUri", 'str')])):  #45 (line in Coconut source)
    """
    data NormalizedUri
    -- a URI that's always written in the same way, so that it can be a key
    """  #49 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('getNormalizedUri',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        getNormalizedUri: str  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNormalizedUri,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNormalizedUri',))  #45 (line in Coconut source)

@deriving(Ord)  #52 (line in Coconut source)
class NormalizedFilePath(_coconut.NamedTuple("NormalizedFilePath", [("uri", 'NormalizedUri'), ("path", 'str')])):  #53 (line in Coconut source)
    """
    data NormalizedFilePath
    -- a file's path after normalise, with its URI
    """  #57 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('uri', 'path')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        uri: NormalizedUri  #53 (line in Coconut source)
        path: str  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri, path,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

    def __show__(self) -> str:  #59 (line in Coconut source)
        return f"NormalizedFilePath {show(self.path)}"  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri', 'path'))  #59 (line in Coconut source)

_FILE = "file:"  #62 (line in Coconut source)
_WINDOWS = "mingw32"  #63 (line in Coconut source)
_OS = _WINDOWS if sys.platform == "win32" else "posix"  #64 (line in Coconut source)


def _unescaped_in_path(systemOS: str, c: str) -> bool:  #67 (line in Coconut source)
    return isUnreserved(c) or c in (":\\/" if systemOS == _WINDOWS else "/")  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unescaped_in_path)  #67 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def filePathToUri(path: str) -> Uri:  #71 (line in Coconut source)
    """
    filePathToUri :: FilePath -> Uri
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(platformAwareFilePathToUri)(_OS, normalise(path))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filePathToUri)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def uriToFilePath(uri: Uri) -> Maybe[str]:  #78 (line in Coconut source)
    """
    uriToFilePath :: Uri -> Maybe FilePath
    -- Nothing if it isn't the URI of a file
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(platformAwareUriToFilePath)(_OS, uri)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriToFilePath)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def platformAwareFilePathToUri(systemOS: str, path: str) -> Uri:  #86 (line in Coconut source)
    """
    platformAwareFilePathToUri :: SystemOS -> FilePath -> Uri
    -- for "mingw32", which is Windows, or any other system
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(Uri)(_FILE + "//" + _uri_path(systemOS, path))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(platformAwareFilePathToUri)  #86 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    def _uri_path(systemOS: str, path: str) -> str:  #94 (line in Coconut source)

        if _coconut.bool():  #97 (line in Coconut source)
            _coconut_where_drive_0, _coconut_where_rest_0 = _split_drive(path)  #101 (line in Coconut source)
            return ("/"  #97 (line in Coconut source)
                + _coconut_where_drive_0.replace("\\", "/")  #98 (line in Coconut source)
                + _escaped_path(_WINDOWS, re.split(r"[\\/]+", _coconut_where_rest_0)))  #99 (line in Coconut source)

        return ("/" if path.startswith("/") else "") + _escaped_path(  #103 (line in Coconut source)
            systemOS, re.split("/+", path.lstrip("/")))  #104 (line in Coconut source)


else:  #94 (line in Coconut source)
    @_coconut_match_params('0 systemOS, path', {"systemOS": 'str', "path": 'str', "return": 'str'})  #94 (line in Coconut source)
    def _uri_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                if _coconut_match_args[0] == (_WINDOWS):  #96 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #96 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                path = _coconut_match_set_name_path  #96 (line in Coconut source)

                _coconut_where_drive_0, _coconut_where_rest_0 = _split_drive(path)  #101 (line in Coconut source)
                return ("/"  #97 (line in Coconut source)
                    + _coconut_where_drive_0.replace("\\", "/")  #98 (line in Coconut source)
                    + _escaped_path(_WINDOWS, re.split(r"[\\/]+", _coconut_where_rest_0)))  #99 (line in Coconut source)


        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("systemOS" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("systemOS")  #102 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #102 (line in Coconut source)
                _coconut_match_set_name_systemOS = _coconut_match_temp_1  #102 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_2  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                systemOS = _coconut_match_set_name_systemOS  #102 (line in Coconut source)
                path = _coconut_match_set_name_path  #102 (line in Coconut source)

                return ("/" if path.startswith("/") else "") + _escaped_path(  #103 (line in Coconut source)
                    systemOS, re.split("/+", path.lstrip("/")))  #104 (line in Coconut source)



        if _coconut_match_check_0 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _uri_path', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




def _escaped_path(systemOS: str, segments: _coconut.typing.Sequence[str]) -> str:  #108 (line in Coconut source)
    return "/".join(  #109 (line in Coconut source)
        [escapeURIString(_coconut_partial(_unescaped_in_path, systemOS), segment) for segment in segments])  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped_path)  #108 (line in Coconut source)


def _split_drive(path: str) -> (_coconut.typing.Tuple[str, str]):  #114 (line in Coconut source)
    """A path of Windows, as its drive, with one slash, and the rest."""  #115 (line in Coconut source)
    _coconut_where_found_0 = re.match(r"([A-Za-z]:)([\\/]*)", path)  #121 (line in Coconut source)


    return (  #116 (line in Coconut source)
        (_coconut_where_found_0[1] + ("\\" if _coconut_where_found_0[2] else ""), path[_coconut_where_found_0.end():])  #117 (line in Coconut source)
        if _coconut_where_found_0 is not None  #118 (line in Coconut source)
        else ("", path))  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_drive)  #114 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def platformAwareUriToFilePath(systemOS: str, uri: Uri) -> Maybe[str]:  #124 (line in Coconut source)
    """
    platformAwareUriToFilePath :: SystemOS -> Uri -> Maybe FilePath
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_file_path)(systemOS, parseURI(uri.getUri))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(platformAwareUriToFilePath)  #124 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    def _file_path(systemOS: str, uri: Maybe[URI]) -> Maybe[str]:  #131 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, URI, 'URI', 5)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut.isinstance(uri, Just) and _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(uri))[0]  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, URI)  #133 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(URI)(_coconut_case_item_0))[0]  #133 (line in Coconut source)
            authority = _coconut.data_fields_tuple(_coconut.fields_of(URI)(_coconut_case_item_0))[1]  #133 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(URI)(_coconut_case_item_0))[2]  #133 (line in Coconut source)
            return Just(  #134 (line in Coconut source)
                _authority(authority) + _from_uri_path(systemOS, unEscapeString(path)))  #135 (line in Coconut source)
        return nothing  #137 (line in Coconut source)


else:  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    @_coconut_match_params('2 systemOS, uri', {"systemOS": 'str', "uri": 'Maybe[URI]', "return": 'Maybe[str]'})  #131 (line in Coconut source)
    def _file_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not _coconut_match_check_1:  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("systemOS" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                _coconut_match_set_name_systemOS = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #133 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #133 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #133 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, URI if TYPE_CHECKING or _coconut_type(URI) is _coconut_type else _coconut_checkable(URI)):  #133 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, URI, 'URI', 5)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                            if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == (_FILE)):  #133 (line in Coconut source)
                                _coconut_match_set_name_authority = _coconut_match_temp_6[1]  #133 (line in Coconut source)
                                _coconut_match_set_name_path = _coconut_match_temp_6[2]  #133 (line in Coconut source)
                                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                    _coconut_match_check_1 = True  #133 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #133 (line in Coconut source)
                                _coconut_match_check_1 = None  #133 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_5, URI, 'URI', 5, ())  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #133 (line in Coconut source)
                        _coconut_match_check_1 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                systemOS = _coconut_match_set_name_systemOS  #133 (line in Coconut source)
                authority = _coconut_match_set_name_authority  #133 (line in Coconut source)
                path = _coconut_match_set_name_path  #133 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #134 (line in Coconut source)
                    _authority(authority) + _from_uri_path(systemOS, unEscapeString(path)))  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2:  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)

                return nothing  #137 (line in Coconut source)



        if not _coconut_match_check_1:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_path', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #131 (line in Coconut source)




if TYPE_CHECKING:  #140 (line in Coconut source)
    def _authority(authority: Maybe[URIAuth]) -> str:  #140 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #140 (line in Coconut source)
            if _coconut.isinstance(authority, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #140 (line in Coconut source)
                pass  #140 (line in Coconut source)
            elif _coconut.isinstance(authority, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #140 (line in Coconut source)
                _coconut.match_unhandled(authority)  #140 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(authority))[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(URIAuth, 3)[0] or URIAuth):  #140 (line in Coconut source)
                    pass  #140 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #140 (line in Coconut source)
            else:  #140 (line in Coconut source)
                _coconut.match_must_be_total(authority)  #140 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, URIAuth, 'URIAuth', 3)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        if _coconut.isinstance(authority, Just) and _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(authority))[0]  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, URIAuth)  #142 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(URIAuth)(_coconut_case_item_2))[1]  #142 (line in Coconut source)
            return name  #142 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #143 (line in Coconut source)
        if _coconut.is_instance(authority, _coconut_case_instance_0):  #143 (line in Coconut source)
            return ""  #143 (line in Coconut source)


        raise _coconut.NotImplementedError  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    @_coconut_match_params('1 authority', {"authority": 'Maybe[URIAuth]', "return": 'str'})  #140 (line in Coconut source)
    def _authority(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        if not _coconut_match_check_2:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #142 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #142 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #142 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, URIAuth if TYPE_CHECKING or _coconut_type(URIAuth) is _coconut_type else _coconut_checkable(URIAuth)):  #142 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, URIAuth, 'URIAuth', 3)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #142 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_10[1]  #142 (line in Coconut source)
                                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                    _coconut_match_check_2 = True  #142 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #142 (line in Coconut source)
                                _coconut_match_check_2 = None  #142 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_9, URIAuth, 'URIAuth', 3, ())  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #142 (line in Coconut source)
                        _coconut_match_check_2 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                name = _coconut_match_set_name_name  #142 (line in Coconut source)

                return name  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #143 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_2 = True  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #143 (line in Coconut source)
                        _coconut_match_check_2 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Nothing, 'Nothing', 0, ())  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)

                return ""  #143 (line in Coconut source)



        if not _coconut_match_check_2:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _authority', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #140 (line in Coconut source)




if TYPE_CHECKING:  #146 (line in Coconut source)
    def _from_uri_path(systemOS: str, path: str) -> str:  #146 (line in Coconut source)

        if _coconut.bool():  #148 (line in Coconut source)
            if len(path) > 1:  #148 (line in Coconut source)
                _coconut_where_drive_1, _coconut_where_rest_1 = _split_drive(path[1:])  #150 (line in Coconut source)
                return _coconut_where_drive_1 + "\\".join(re.split(r"[\\/]+", _coconut_where_rest_1))  #149 (line in Coconut source)

        return path  #151 (line in Coconut source)


else:  #146 (line in Coconut source)
    @_coconut_match_params('1 systemOS, path', {"systemOS": 'str', "path": 'str', "return": 'str'})  #146 (line in Coconut source)
    def _from_uri_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_3:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                if _coconut_match_args[0] == (_WINDOWS):  #148 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #148 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_13  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_3 = True  #148 (line in Coconut source)
            if _coconut_match_check_3:  #148 (line in Coconut source)
                path = _coconut_match_set_name_path  #148 (line in Coconut source)
                if len(path) > 1:  #148 (line in Coconut source)

                    _coconut_where_drive_1, _coconut_where_rest_1 = _split_drive(path[1:])  #150 (line in Coconut source)
                    return _coconut_where_drive_1 + "\\".join(re.split(r"[\\/]+", _coconut_where_rest_1))  #149 (line in Coconut source)

                else:  #148 (line in Coconut source)
                    _coconut_match_check_3 = False  #148 (line in Coconut source)

        if not _coconut_match_check_3:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #151 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_14  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_3 = True  #151 (line in Coconut source)
            if _coconut_match_check_3:  #151 (line in Coconut source)
                path = _coconut_match_set_name_path  #151 (line in Coconut source)

                return path  #151 (line in Coconut source)



        if _coconut_match_check_3 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_uri_path', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)




@_coconut_tco  #154 (line in Coconut source)
def toNormalizedUri(uri: Uri) -> NormalizedUri:  #154 (line in Coconut source)
    """
    toNormalizedUri :: Uri -> NormalizedUri
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(NormalizedUri)(_normalized(_named_again(uri, uriToFilePath(uri)).getUri))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNormalizedUri)  #154 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _named_again(uri: Uri, path: Maybe[str]) -> Uri:  #161 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #161 (line in Coconut source)
            if _coconut.isinstance(path, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(path, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #161 (line in Coconut source)
                pass  #161 (line in Coconut source)
            else:  #161 (line in Coconut source)
                _coconut.match_must_be_total(path)  #161 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        if _coconut.isinstance(path, Just):  #163 (line in Coconut source)
            _coconut_case_path_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(path))[0]  #163 (line in Coconut source)
            return filePathToUri(_coconut_case_path_0)  #163 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(path, _coconut_case_instance_1):  #164 (line in Coconut source)
            return uri  #164 (line in Coconut source)


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('2 uri, path', {"uri": 'Uri', "path": 'Maybe[str]', "return": 'Uri'})  #161 (line in Coconut source)
    def _named_again(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_4:  #163 (line in Coconut source)
            if _coconut_match_args_len == 2:  #163 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #163 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_16[0]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_4 = True  #163 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #163 (line in Coconut source)
                        _coconut_match_check_4 = None  #163 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, Just, 'Just', 1, ())  #163 (line in Coconut source)
            if _coconut_match_check_4:  #163 (line in Coconut source)
                path = _coconut_match_set_name_path  #163 (line in Coconut source)

                return _coconut_tail_call_of(filePathToUri)(path)  #163 (line in Coconut source)

        if not _coconut_match_check_4:  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("uri" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #164 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_4 = True  #164 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #164 (line in Coconut source)
                        _coconut_match_check_4 = None  #164 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_17, Nothing, 'Nothing', 0, ())  #164 (line in Coconut source)
            if _coconut_match_check_4:  #164 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #164 (line in Coconut source)

                return uri  #164 (line in Coconut source)



        if not _coconut_match_check_4:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named_again', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #161 (line in Coconut source)




@_coconut_tco  #167 (line in Coconut source)
def _normalized(uri: str) -> str:  #167 (line in Coconut source)
    _coconut_where_prefix_0 = _FILE + "//"  #176 (line in Coconut source)


    if uri.startswith(_coconut_where_prefix_0):  #173 (line in Coconut source)
        return _coconut_where_prefix_0 + escapeURIString(_coconut_partial(  #169 (line in Coconut source)
                _unescaped_in_path, _OS),  #170 (line in Coconut source)
                unEscapeString(uri[len(_coconut_where_prefix_0):]))  #171 (line in Coconut source)
    return _coconut_tail_call_of(escapeURIString)(isUnescapedInURI, unEscapeString(uri))  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normalized)  #167 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def fromNormalizedUri(uri: NormalizedUri) -> Uri:  #179 (line in Coconut source)
    """
    fromNormalizedUri :: NormalizedUri -> Uri
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(Uri)(uri.getNormalizedUri)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNormalizedUri)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def toNormalizedFilePath(path: str) -> NormalizedFilePath:  #186 (line in Coconut source)
    """
    toNormalizedFilePath :: FilePath -> NormalizedFilePath
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(NormalizedFilePath)(NormalizedUri(filePathToUri(path).getUri), normalise(path))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNormalizedFilePath)  #186 (line in Coconut source)


def fromNormalizedFilePath(path: NormalizedFilePath) -> str:  #193 (line in Coconut source)
    """
    fromNormalizedFilePath :: NormalizedFilePath -> FilePath
    """  #196 (line in Coconut source)
    return path.path  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNormalizedFilePath)  #193 (line in Coconut source)


def normalizedFilePathToUri(path: NormalizedFilePath) -> NormalizedUri:  #200 (line in Coconut source)
    """
    normalizedFilePathToUri :: NormalizedFilePath -> NormalizedUri
    """  #203 (line in Coconut source)
    return path.uri  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizedFilePathToUri)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def uriToNormalizedFilePath(uri: NormalizedUri) -> Maybe[NormalizedFilePath]:  #207 (line in Coconut source)
    """
    uriToNormalizedFilePath :: NormalizedUri -> Maybe NormalizedFilePath
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U24_U3e))(_coconut_partial(NormalizedFilePath, uri), uriToFilePath(fromNormalizedUri(uri)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriToNormalizedFilePath)  #207 (line in Coconut source)


emptyNormalizedUri = NormalizedUri("file://")  #214 (line in Coconut source)
emptyNormalizedFilePath = NormalizedFilePath(emptyNormalizedUri, "")  #215 (line in Coconut source)


__all__ = [  #218 (line in Coconut source)
    "emptyNormalizedFilePath",  #219 (line in Coconut source)
    "emptyNormalizedUri",  #220 (line in Coconut source)
    "filePathToUri",  #221 (line in Coconut source)
    "fromNormalizedFilePath",  #222 (line in Coconut source)
    "fromNormalizedUri",  #223 (line in Coconut source)
    "NormalizedFilePath",  #224 (line in Coconut source)
    "normalizedFilePathToUri",  #225 (line in Coconut source)
    "NormalizedUri",  #226 (line in Coconut source)
    "platformAwareFilePathToUri",  #227 (line in Coconut source)
    "platformAwareUriToFilePath",  #228 (line in Coconut source)
    "toNormalizedFilePath",  #229 (line in Coconut source)
    "toNormalizedUri",  #230 (line in Coconut source)
    "Uri",  #231 (line in Coconut source)
    "uriToFilePath",  #232 (line in Coconut source)
    "uriToNormalizedFilePath"]  #233 (line in Coconut source)
