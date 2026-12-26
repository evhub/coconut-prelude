#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6506f40f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/HTTP/Client/MultipartFormData.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Client.MultipartFormData: sending a form that has files in it.

    req = await formDataBody([
        partBS("title", b"Bleaurgh"),
        partFileSource("file", "/home/me/a.jpg"),
    ], parseRequest_("http://example.com/upload"))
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



import os as _os  #10 (line in Coconut source)
import secrets as _secrets  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import asTypeOf  #14 (line in Coconut source)
from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import mappend  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.foldable import sequenceA  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.show import showsPrec  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBody  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyStreamChunked  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import streamFile  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import _gives_file  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #27 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #27 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #27 (line in Coconut source)
from prelude.Network.Mime import MimeType  #28 (line in Coconut source)
from prelude.Network.Mime import defaultMimeLookup  #28 (line in Coconut source)


class Part(_coconut.NamedTuple("Part", [("partName", 'str'), ("partFilename", 'Maybe[str]'), ("partContentType", 'Maybe[MimeType]'), ("partHeaders", '_coconut.typing.Sequence[Header]'), ("partGetBody", 'T.Any')])):  #31 (line in Coconut source)
    """
    data PartM m = Part {
        partName :: Text, partFilename :: Maybe String, partContentType :: Maybe MimeType,
        partHeaders :: [Header], partGetBody :: m RequestBody
    }
    -- one <input> of a form
    """  #44 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('partName', 'partFilename', 'partContentType', 'partHeaders', 'partGetBody')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        partName: str  #31 (line in Coconut source)
        partFilename: Maybe[str]  #31 (line in Coconut source)
        partContentType: Maybe[MimeType]  #31 (line in Coconut source)
        partHeaders: _coconut.typing.Sequence[Header]  #31 (line in Coconut source)
        partGetBody: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (partName, partFilename, partContentType, partHeaders, partGetBody,) = _coconut.data_field_getters(5)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    def __show__(self) -> str:  #46 (line in Coconut source)
        return "Part " + " ".join(  #46 (line in Coconut source)
            [*(showsPrec(11, x)("") for x in self[:4]), "<m (RequestBody m)>"])  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('partName', 'partFilename', 'partContentType', 'partHeaders', 'partGetBody'))  #46 (line in Coconut source)

def partBS(name: str, contents: bytes) -> Part:  #51 (line in Coconut source)
    """
    partBS :: Applicative m => Text -> ByteString -> PartM m
    """  #54 (line in Coconut source)
    return Part(name, nothing, nothing, [], pure(RequestBodyBS(contents)))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partBS)  #51 (line in Coconut source)


partLBS = partBS  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def partFile(name: str, path: str) -> Part:  #61 (line in Coconut source)
    """
    partFile :: Text -> FilePath -> Part
    -- a file, all of it read first
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(partFileRequestBodyM)(name, path, fmap(RequestBodyBS, IO(lambda: _read(path))))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partFile)  #61 (line in Coconut source)


def _read(path: str) -> bytes:  #69 (line in Coconut source)
    with open(path, "rb") as f:  #70 (line in Coconut source)
        return f.read()  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #69 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def partFileSource(name: str, path: str) -> Part:  #74 (line in Coconut source)
    """
    partFileSource :: Text -> FilePath -> Part
    -- a file, read as it's sent
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(partFileRequestBodyM)(name, path, streamFile(path))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partFileSource)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def partFileSourceChunked(name: str, path: str) -> Part:  #82 (line in Coconut source)
    """
    partFileSourceChunked :: Text -> FilePath -> Part
    -- a file, without finding out how long it is
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(partFileRequestBody)(name, path, RequestBodyStreamChunked(_gives_file(path)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partFileSourceChunked)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def partFileRequestBody(name: str, path: str, body: RequestBody) -> Part:  #90 (line in Coconut source)
    """
    partFileRequestBody :: Applicative m => Text -> FilePath -> RequestBody -> PartM m
    -- body, as if it were the file at path
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(partFileRequestBodyM)(name, path, pure(body))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partFileRequestBody)  #90 (line in Coconut source)


def partFileRequestBodyM(name: str, path: str, get_body: T.Any) -> Part:  #98 (line in Coconut source)
    """
    partFileRequestBodyM :: Text -> FilePath -> m RequestBody -> PartM m
    """  #101 (line in Coconut source)
    return Part(name, Just(path), Just(defaultMimeLookup(path)), [], get_body)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partFileRequestBodyM)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def addPartHeaders(part: Part, headers: _coconut.typing.Sequence[T.Any]) -> Part:  #105 (line in Coconut source)
    """
    addPartHeaders :: PartM m -> [Header] -> PartM m
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(part._replace)(partHeaders=[*part.partHeaders, *map(_to_header, headers)])  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPartHeaders)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _quoted(name: str) -> bytes:  #112 (line in Coconut source)
    """What browsers do with the characters that would end a name early (which Haskell leaves as they are)."""  #113 (line in Coconut source)
    return _coconut_tail_call_of(name.encode().replace(b'"', b"%22").replace(b"\r", b"%0D").replace)(b"\n", b"%0A")  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #112 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def renderPart(boundary: bytes, part: Part) -> T.Any:  #117 (line in Coconut source)
    """
    renderPart :: Functor m => ByteString -> PartM m -> m RequestBody
    """  #120 (line in Coconut source)
    _coconut_where_file_name_0 = maybe(  #125 (line in Coconut source)
        b"",  #126 (line in Coconut source)
        lambda path: b'; filename="' + _quoted(_os.path.basename(path)) + b'"',  #127 (line in Coconut source)
        part.partFilename)  #128 (line in Coconut source)
    _coconut_where_content_type_0 = maybe(b"", (_coconut_left_section(_coconut.operator.add, b"\r\nContent-Type: ")), part.partContentType)  #130 (line in Coconut source)
    _coconut_where_others_0 = b"".join(  #131 (line in Coconut source)
        (b"\r\n" + key.original + b": " + value for key, value in part.partHeaders))  #132 (line in Coconut source)
    _coconut_where_disposition_0 = (  #134 (line in Coconut source)
        b'Content-Disposition: form-data; name="'  #135 (line in Coconut source)
        + _quoted(part.partName)  #136 (line in Coconut source)
        + b'"'  #137 (line in Coconut source)
        + _coconut_where_file_name_0)  #138 (line in Coconut source)
    _coconut_where_head_0 = (  #140 (line in Coconut source)
        b"--"  #141 (line in Coconut source)
        + boundary  #142 (line in Coconut source)
        + b"\r\n"  #143 (line in Coconut source)
        +  #144 (line in Coconut source)
        _coconut_where_disposition_0 + _coconut_where_content_type_0 + _coconut_where_others_0 + b"\r\n\r\n")  #147 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(  #121 (line in Coconut source)
        lambda body: (mappend)((mappend)(RequestBodyBS(_coconut_where_head_0), body), RequestBodyBS(b"\r\n")),  #122 (line in Coconut source)
        part.partGetBody)  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPart)  #117 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def renderParts(boundary: bytes, parts: _coconut.typing.Sequence[Part]) -> T.Any:  #151 (line in Coconut source)
    """
    renderParts :: Applicative m => ByteString -> [PartM m] -> m RequestBody
    """  #154 (line in Coconut source)
    _coconut_where_end_0 = RequestBodyBS(b"--" + boundary + b"--\r\n")  #159 (line in Coconut source)


    #: webkitBoundary :: IO ByteString
    #: -- something that won't be in any of the parts
    return _coconut_tail_call_of(fmap)(  #155 (line in Coconut source)
        lambda bodies: reduce(mappend, [*bodies, _coconut_where_end_0]),  #156 (line in Coconut source)
        sequenceA([renderPart(boundary, part) for part in parts]))  #157 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderParts)  #151 (line in Coconut source)


webkitBoundary: IO[bytes] = IO(  #164 (line in Coconut source)
    lambda: b"----WebKitFormBoundary" + _secrets.token_hex(8).encode())  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #164 (line in Coconut source)
    _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def formDataBody(parts: _coconut.typing.Sequence[Part], req: Request) -> IO[Request]:  #169 (line in Coconut source)
    """
    formDataBody :: MonadIO m => [Part] -> Request -> m Request
    -- a POST of the form
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of((bind))(webkitBoundary,  #174 (line in Coconut source)
        (lambda boundary:  #175 (line in Coconut source)
        (asTypeOf)(  #177 (line in Coconut source)
        formDataBodyWithBoundary(  #175 (line in Coconut source)
            boundary, parts, req),  #176 (line in Coconut source)
        IO.__pure__(req))))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formDataBody)  #169 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def formDataBodyWithBoundary(boundary: bytes, parts: _coconut.typing.Sequence[Part], req: Request) -> T.Any:  #181 (line in Coconut source)
    """
    formDataBodyWithBoundary :: Applicative m => ByteString -> [PartM m] -> Request -> m Request
    """  #184 (line in Coconut source)
    _coconut_where_headers_0 = [  #189 (line in Coconut source)
        (hContentType, b"multipart/form-data; boundary=" + boundary),  #190 (line in Coconut source)
        *(header for header in req.requestHeaders if header[0] != hContentType)]  #191 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(  #185 (line in Coconut source)
        lambda body: req._replace(method=b"POST", requestHeaders=_coconut_where_headers_0, requestBody=body),  #186 (line in Coconut source)
        renderParts(boundary, parts))  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formDataBodyWithBoundary)  #181 (line in Coconut source)


__all__ = [  #195 (line in Coconut source)
    "Part",  #196 (line in Coconut source)
    "partBS",  #197 (line in Coconut source)
    "partLBS",  #198 (line in Coconut source)
    "partFile",  #199 (line in Coconut source)
    "partFileSource",  #200 (line in Coconut source)
    "partFileSourceChunked",  #201 (line in Coconut source)
    "partFileRequestBody",  #202 (line in Coconut source)
    "partFileRequestBodyM",  #203 (line in Coconut source)
    "addPartHeaders",  #204 (line in Coconut source)
    "renderPart",  #205 (line in Coconut source)
    "renderParts",  #206 (line in Coconut source)
    "webkitBoundary",  #207 (line in Coconut source)
    "formDataBody",  #208 (line in Coconut source)
    "formDataBodyWithBoundary"]  #209 (line in Coconut source)
