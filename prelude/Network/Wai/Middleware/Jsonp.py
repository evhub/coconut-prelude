#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb003f464

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/Jsonp.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.Jsonp (from the wai-extra package): JSON as a script
that calls a function with it, for pages from other sites. Network.Wai.
Middleware.Cors is the way to do this now.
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



import re as _re  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #12 (line in Coconut source)
from prelude.Data.List import lookup  #13 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAccept  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #14 (line in Coconut source)
from prelude.Network.Wai import Application  #21 (line in Coconut source)
from prelude.Network.Wai import Middleware  #21 (line in Coconut source)
from prelude.Network.Wai import Request  #21 (line in Coconut source)
from prelude.Network.Wai import Response  #21 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #21 (line in Coconut source)
from prelude.Network.Wai import StreamingBody  #21 (line in Coconut source)
from prelude.Network.Wai import responseStream  #21 (line in Coconut source)
from prelude.Network.Wai import responseToStream  #21 (line in Coconut source)

# (what else might be in it could be a script of someone's own)
_CALLBACK = _re.compile(br"[A-Za-z_$][A-Za-z0-9_$.\[\]]*")  #33 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _jsonp(  #36 (line in Coconut source)
    app: Application,  #37 (line in Coconut source)
    req: Request,  #38 (line in Coconut source)
    respond: _coconut.typing.Callable[[Response], IO[ResponseReceived]]  #39 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #40 (line in Coconut source)
    _coconut_case_match_to_0 = _callback(req)  #41 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #42 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #42 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #42 (line in Coconut source)
            _coconut_case_match_check_0 = True  #42 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #42 (line in Coconut source)
        return _coconut_tail_call_of(app)(req, respond)  #42 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #43 (line in Coconut source)
            name = _coconut_sentinel  #43 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #43 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1[0]  #43 (line in Coconut source)
                _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0:  #43 (line in Coconut source)
            name = _coconut_match_set_name_name  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            return _coconut_tail_call_of(app)(  #43 (line in Coconut source)
                req._replace(  #44 (line in Coconut source)
                    requestHeaders=_changed(hAccept, b"application/json", req.requestHeaders)),  #45 (line in Coconut source)
                lambda res: _called(name, res, respond))  #47 (line in Coconut source)


    #: jsonp :: Middleware
    #: -- for requests that accept text/javascript, and say what function to call
    #: --  with ?callback=... (which has to look like one, unlike in Haskell)
    if _coconut_case_match_check_0 is False:  #41 (line in Coconut source)
        if TYPE_CHECKING:  #41 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #41 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #41 (line in Coconut source)
                _coconut.match_already_handled()  #41 (line in Coconut source)
            else:  #41 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #41 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #41 (line in Coconut source)

    raise _coconut_MatchError('match _callback(req):', _coconut_case_match_to_0)  #41 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jsonp)  #36 (line in Coconut source)


jsonp: Middleware = lambda app: _coconut_partial(_jsonp, app)  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _callback(req: Request) -> Maybe[bytes]:  #57 (line in Coconut source)
    _coconut_where_accepted_0 = maybe(b"", ident, lookup(hAccept, req.requestHeaders))  #63 (line in Coconut source)


    return _coconut_tail_call_of((bind))(maybe(nothing, ident, lookup(b"callback", req.queryString)), (lambda name: (  #58 (line in Coconut source)
        Just(name)  #59 (line in Coconut source)
        if b"text/javascript" in _coconut_where_accepted_0 and _CALLBACK.fullmatch(name)  #60 (line in Coconut source)
        else nothing)))  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_callback)  #57 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _called(  #66 (line in Coconut source)
    name: bytes,  #67 (line in Coconut source)
    res: Response,  #68 (line in Coconut source)
    respond: _coconut.typing.Callable[[Response], IO[ResponseReceived]]  #69 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #70 (line in Coconut source)
    status, headers, with_body = responseToStream(res)  #71 (line in Coconut source)
    is_json = maybe(b"", ident, lookup(hContentType, headers)).startswith(  #72 (line in Coconut source)
        b"application/json")  #73 (line in Coconut source)
    # (a script's length isn't that of the JSON)
    changed = [  #76 (line in Coconut source)
        (k, v)  #77 (line in Coconut source)
        for k, v in _changed(hContentType, b"text/javascript", headers)  #78 (line in Coconut source)
        if k != hContentLength]  #79 (line in Coconut source)

    @_coconut_tco  #82 (line in Coconut source)
    def answer(  #82 (line in Coconut source)
        body: StreamingBody  #83 (line in Coconut source)
        ) -> IO[  #84 (line in Coconut source)
        ResponseReceived]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(respond)(responseStream(status, changed, lambda write, flush:  #86 (line in Coconut source)
            ((bind)(  #89 (line in Coconut source)
            (bind)(  #88 (line in Coconut source)
            write(byteString(name + b"(")),  #87 (line in Coconut source)
            (lambda _: body(write, flush))),  #88 (line in Coconut source)
            (lambda _: write(byteString(b")")))))))  #89 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None,  #82 (line in Coconut source)
        lambda: {"StreamingBody": lambda: StreamingBody,  #83 (line in Coconut source)
        "IO": lambda: IO,  #84 (line in Coconut source)
        "ResponseReceived": lambda: ResponseReceived})  #85 (line in Coconut source)


    if is_json:  #92 (line in Coconut source)
        return _coconut_tail_call_of(with_body)(answer)  #92 (line in Coconut source)
    return _coconut_tail_call_of(respond)(res)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_called)  #66 (line in Coconut source)


def _changed(name: HeaderName, value: bytes, headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Sequence[Header]:  #95 (line in Coconut source)
    return [(name, value), *((k, v) for k, v in headers if k != name)]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #95 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "jsonp",]  #100 (line in Coconut source)
