#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47e7ebfe

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Servant/Multipart/Client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Multipart.Client (the servant-multipart-client package): sending forms
with files. A client function for an API with a MultipartForm has the form itself
as an argument (Haskell's also has a boundary, from genBoundary):

    from prelude.Servant.Multipart.Client import genBoundary

    post = client("posts" / MultipartForm(Tmp, Post_) / Post([JSON], int))
    runClientM(post(Post_("Hello", FileData("", "a.png", "image/png", "img/a.png"))), env)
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



import secrets as _secrets  #12 (line in Coconut source)
import string as _string  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import seqM  #16 (line in Coconut source)
from prelude.base.instances import instance  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.Data.Conduit import yield_  #19 (line in Coconut source)
from prelude.Network.HTTP.Media import addParameter  #20 (line in Coconut source)
from prelude.Network.HTTP.Media import mkMediaType  #20 (line in Coconut source)
from prelude.Servant.Client.Internal import Request  #21 (line in Coconut source)
from prelude.Servant.Client.Internal import setRequestBody  #21 (line in Coconut source)
from prelude.Servant.Multipart.API import FileData  #22 (line in Coconut source)
from prelude.Servant.Multipart.API import Input  #22 (line in Coconut source)
from prelude.Servant.Multipart.API import Mem  #22 (line in Coconut source)
from prelude.Servant.Multipart.API import MultipartData  #22 (line in Coconut source)
from prelude.Servant.Multipart.API import MultipartFormOf  #22 (line in Coconut source)
from prelude.Servant.Multipart.API import toMultipart  #22 (line in Coconut source)


#: genBoundary :: IO ByteString
#: -- something that won't be in any of the files
genBoundary: IO[bytes] = IO(lambda: "".join(  #34 (line in Coconut source)
    [_secrets.choice(_string.ascii_letters + _string.digits) for _ in range(55)]  #35 (line in Coconut source)
    ).encode())  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #34 (line in Coconut source)
    _coconut.globals())  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def _quoted(text: str) -> bytes:  #39 (line in Coconut source)
    """Text in quotes, without letting it end them, or the line."""  #40 (line in Coconut source)
    return _coconut_tail_call_of(text.replace("\\", "\\\\")  #41 (line in Coconut source)
        .replace('"', '\\"')  #43 (line in Coconut source)
        .replace("\r", "%0D")  #44 (line in Coconut source)
        .replace("\n", "%0A")  #45 (line in Coconut source)
        .encode)()  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #39 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _header_value(text: str) -> bytes:  #50 (line in Coconut source)
    return _coconut_tail_call_of(text.replace("\r", "").replace("\n", "").encode)()  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header_value)  #50 (line in Coconut source)


def _head(boundary: bytes, name: str, more: bytes, ctype: bytes) -> bytes:  #54 (line in Coconut source)
    return (b"--" + boundary  #55 (line in Coconut source)
        + b'\r\nContent-Disposition: form-data; name="' + _quoted(name) + b'"' + more  #56 (line in Coconut source)
        + b"\r\nContent-Type: " + ctype + b"\r\n\r\n")  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_head)  #54 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _input_head(boundary: bytes, x: Input) -> bytes:  #61 (line in Coconut source)
    return _coconut_tail_call_of(_head)(boundary, x.iName, b"", b"text/plain; charset=utf-8")  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input_head)  #61 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _file_head(boundary: bytes, x: FileData[T.Any]) -> bytes:  #65 (line in Coconut source)
    return _coconut_tail_call_of(_head)(  #66 (line in Coconut source)
        boundary,  #67 (line in Coconut source)
        x.fdInputName,  #68 (line in Coconut source)
        b'; filename="' + _quoted(x.fdFileName) + b'"',  #69 (line in Coconut source)
        _header_value(x.fdFileCType))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_head)  #65 (line in Coconut source)


def multipartToBody(  #74 (line in Coconut source)
    backend: T.Any,  #75 (line in Coconut source)
    boundary: bytes,  #76 (line in Coconut source)
    form: MultipartData[T.Any]  #77 (line in Coconut source)
    ) -> T.Any:  #78 (line in Coconut source)
    """
    multipartToBody :: MultipartClient tag => ByteString -> MultipartData tag -> RequestBody
    -- bytes, or if the files aren't in memory, a conduit that reads each when
    --  it's its turn
    """  #83 (line in Coconut source)
    _coconut_where_inputs_0 = b"".join(  #97 (line in Coconut source)
        (_input_head(boundary, x) + x.iValue.encode() + b"\r\n" for x in form.inputs))  #98 (line in Coconut source)
    _coconut_where_files_0 = [(_file_head(boundary, x), x) for x in form.files]  #100 (line in Coconut source)
    _coconut_where_end_0 = b"--" + boundary + b"--\r\n"  #101 (line in Coconut source)
    _coconut_where_load_0 = method(backend, "__loadFile__")  #102 (line in Coconut source)


    return (  #84 (line in Coconut source)
        b"".join([_coconut_where_inputs_0, *[head + x.fdPayload + b"\r\n" for head, x in _coconut_where_files_0], _coconut_where_end_0])  #85 (line in Coconut source)
        if backend is Mem  #86 (line in Coconut source)
        else reduce(seqM, [  #87 (line in Coconut source)
            yield_(_coconut_where_inputs_0), *[  #88 (line in Coconut source)
                piece  #90 (line in Coconut source)
                for head, x in  #91 (line in Coconut source)
                _coconut_where_files_0 for piece in (yield_(head), _coconut_where_load_0(x.fdPayload), yield_(b"\r\n"))],  #92 (line in Coconut source)
            yield_(_coconut_where_end_0)]))  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(multipartToBody)  #74 (line in Coconut source)


@instance(MultipartFormOf)  #105 (line in Coconut source)
class _HasClientMultipart():  #106 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def __addToRequest__(self: T.Any, req: Request, form: T.Any) -> Request:  #107 (line in Coconut source)
        _coconut_where_boundary_0 = unIO(genBoundary)  #113 (line in Coconut source)


        return _coconut_tail_call_of(setRequestBody)(  #108 (line in Coconut source)
            multipartToBody(self.backend, _coconut_where_boundary_0, toMultipart(form)),  #109 (line in Coconut source)
            addParameter(mkMediaType("multipart", "form-data"), "boundary", _coconut_where_boundary_0),  #110 (line in Coconut source)
            req)  #111 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #113 (line in Coconut source)

__all__ = [  #116 (line in Coconut source)
    "genBoundary",  #117 (line in Coconut source)
    "multipartToBody"]  #118 (line in Coconut source)
