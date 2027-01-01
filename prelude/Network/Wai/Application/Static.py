#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x82d8fc2f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Network/Wai/Application/Static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Application.Static (the wai-app-static package): an application
that serves files.

    run(3000, staticApp(defaultFileServerSettings("public")))   # with index.html, or a list of what's in a folder
    run(3000, staticApp(defaultWebAppSettings("static")))       # files that browsers can keep, and no folders
    run(3000, staticApp(embeddedSettings([("index.html", b"<p>Hello")])))

It knows when a browser has a file already, and never serves hidden files, or
anything outside of the folder. WaiAppStatic.Types has the settings, and
WaiAppStatic.CmdLine a command: python -m prelude.WaiAppStatic.CmdLine -d public

Network.Wai.Middleware.Static is for an application that has some files too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import base64 as _base64  #16 (line in Coconut source)
import email.utils as _email  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Data.List import lookup  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCacheControl  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hETag  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfModifiedSince  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfNoneMatch  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hLastModified  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status302  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status304  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status403  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status404  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status405  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import encodePathSegments  #37 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import encodePathSegmentsRelative  #37 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQuery  #37 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #42 (line in Coconut source)
from prelude.Network.Wai import Application  #43 (line in Coconut source)
from prelude.Network.Wai import Request  #43 (line in Coconut source)
from prelude.Network.Wai import Response  #43 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #43 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Embedded import embeddedSettings  #44 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Filesystem import defaultFileServerSettings  #45 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Filesystem import defaultWebAppSettings  #45 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Filesystem import webAppSettingsWithLookup  #45 (line in Coconut source)
from prelude.WaiAppStatic.Types import File  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import Folder  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import LookupResult  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRFile  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRFolder  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRNotFound  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import MaxAge  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import MaxAgeForever  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import MaxAgeSeconds  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import NoCache  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import NoMaxAge  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import NoStore  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import Pieces  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import StaticSettings  #48 (line in Coconut source)
from prelude.WaiAppStatic.Types import toPieces  #48 (line in Coconut source)


def staticApp(settings: StaticSettings) -> Application:  #67 (line in Coconut source)
    """
    staticApp :: StaticSettings -> Application
    """  #70 (line in Coconut source)
    return lambda req, respond: _answer(settings, req).__bind__(  #71 (line in Coconut source)
        lambda found: maybe(_not_found(settings), const, fmap(respond, found))(req, respond))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticApp)  #67 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _not_found(settings: StaticSettings) -> Application:  #76 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #76 (line in Coconut source)
        lambda _, respond: respond(_plain(status404, b"File not found")),  #77 (line in Coconut source)
        ident,  #78 (line in Coconut source)
        settings.ss404Handler)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_found)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _plain(status: Status, message: bytes, *headers: (_coconut.typing.Tuple[T.Any, bytes])) -> Response:  #83 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(status, [(hContentType, b"text/plain"), *headers], message)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #83 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _redirect(location: bytes) -> Response:  #87 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(  #87 (line in Coconut source)
        status302, b"Redirect", ("Location", location))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirect)  #87 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _answer(settings: StaticSettings, req: Request) -> IO[Maybe[Response]]:  #92 (line in Coconut source)
    """What there is for a request, or Nothing if there isn't anything."""  #93 (line in Coconut source)
    if req.requestMethod not in (b"GET", b"HEAD"):  #94 (line in Coconut source)
        return _coconut_tail_call_of(_done)(  #95 (line in Coconut source)
            _plain(status405, b"Only GET or HEAD is supported", ("Allow", b"GET, HEAD")))  #96 (line in Coconut source)
    _coconut_case_match_to_0 = tuple(req.pathInfo)  #98 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #99 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #99 (line in Coconut source)
        name = _coconut.unmatched  #99 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == ".hidden"):  #99 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_0[1]  #99 (line in Coconut source)
        _coconut_case_match_check_0 = True  #99 (line in Coconut source)
    if _coconut_case_match_check_0:  #99 (line in Coconut source)
        name = _coconut_match_set_name_name  #99 (line in Coconut source)
    if _coconut_case_match_check_0 and not (name in _ICONS):  #99 (line in Coconut source)
        _coconut_case_match_check_0 = False  #99 (line in Coconut source)

    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #99 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (".hidden", name)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            assert name in _ICONS  #99 (line in Coconut source)
        return _coconut_tail_call_of(_done)(  #100 (line in Coconut source)
            responseLBS(status200, [(hContentType, b"image/png"),], _ICONS[name]))  #101 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #104 (line in Coconut source)
            _done(_plain(status403, b"Forbidden")),  #105 (line in Coconut source)
            _coconut_partial(_answer_pieces, settings, req),  #106 (line in Coconut source)
            toPieces(req.pathInfo))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #92 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _done(res: Response) -> IO[Maybe[Response]]:  #111 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(res))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #111 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _answer_pieces(  #114 (line in Coconut source)
    settings: StaticSettings,  #115 (line in Coconut source)
    req: Request,  #116 (line in Coconut source)
    pieces: Pieces  #117 (line in Coconut source)
    ) -> IO[Maybe[Response]]:  #118 (line in Coconut source)
    if any((not piece.name for piece in pieces[:-1])):  #119 (line in Coconut source)
        # (a//b is a/b)
        names = [piece.name for piece in pieces if piece.name] + ["",] * (  #121 (line in Coconut source)
            not pieces[-1].name)  #122 (line in Coconut source)
        path = (  #124 (line in Coconut source)
            (settings.ssMkRedirect)(pieces,  #127 (line in Coconut source)
            (toLazyByteString)(  #126 (line in Coconut source)
            encodePathSegments(names))))  #125 (line in Coconut source)
        return _coconut_tail_call_of(_done)(_redirect(path + renderQuery(True, req.queryString)))  #129 (line in Coconut source)
    return _coconut_tail_call_of(_look_up(settings, pieces).__bind__)(_coconut_partial(_respond_with, settings, req, pieces))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_pieces)  #114 (line in Coconut source)


@do  #133 (line in Coconut source)
@_coconut_lazy_annotated  #134 (line in Coconut source)
async def _look_up(settings: StaticSettings, pieces: Pieces) -> IO[(_coconut.typing.Tuple[LookupResult, bool])]:  #134 (line in Coconut source)
    """What's at a path, and whether it's the index of the folder that is."""  #135 (line in Coconut source)
    result = await settings.ssLookupFile(pieces)  #136 (line in Coconut source)
    if (isinstance)(result, LRFile):  #137 (line in Coconut source)
        return IO(lambda: (result, False))  #138 (line in Coconut source)
    folder = [piece for piece in pieces if piece.name]  #139 (line in Coconut source)
    index = await _first_found(  #140 (line in Coconut source)
        settings, [[*folder, name] for name in settings.ssIndices])  #141 (line in Coconut source)
    return IO(lambda: (result, False) if (isinstance)(index, LRNotFound) else (index, True))  #143 (line in Coconut source)



if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _first_found(settings: StaticSettings, paths: _coconut.typing.Sequence[Pieces]) -> IO[LookupResult]:  #146 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((paths,)))  #148 (line in Coconut source)
        if _coconut.isinstance(paths, _coconut.abc.Sequence) and not _coconut.isinstance(paths, (_coconut.str, _coconut.bytes)) and _coconut.len(paths) == 0:  #148 (line in Coconut source)
            return IO(LRNotFound)  #148 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((paths,)))  #149 (line in Coconut source)
        if _coconut.isinstance(paths, _coconut.abc.Sequence) and not _coconut.isinstance(paths, (_coconut.str, _coconut.bytes)) and _coconut.len(paths) >= 1:  #149 (line in Coconut source)
            path = paths[0]  # pyright: ignore[reportGeneralTypeIssues]  #149 (line in Coconut source)
            rest = _coconut.list(paths)[1:]  #149 (line in Coconut source)
            return settings.ssLookupFile(path).__bind__(  #149 (line in Coconut source)
                lambda found: _first_found(settings, rest) if (isinstance)(found, LRNotFound) else IO(  #150 (line in Coconut source)
                    lambda: found))  #151 (line in Coconut source)


        raise _coconut.NotImplementedError  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('2 settings, paths', {"settings": 'StaticSettings', "paths": '_coconut.typing.Sequence[Pieces]', "return": 'IO[LookupResult]'})  #146 (line in Coconut source)
    def _first_found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        if not _coconut_match_check_0:  #148 (line in Coconut source)
            if not TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #148 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #148 (line in Coconut source)
                if _coconut_match_args_len == 2:  #148 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #148 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #148 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(LRNotFound)  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #149 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("settings" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_args[0]  #149 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #149 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #149 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_1[0]  #149 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.list(_coconut_match_temp_1)[1:]  #149 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_2  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    settings = _coconut_match_set_name_settings  #149 (line in Coconut source)
                    path = _coconut_match_set_name_path  #149 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #149 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #149 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(settings, [path] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)

                    return _coconut_tail_call_of(settings.ssLookupFile(path).__bind__)(  #149 (line in Coconut source)
                        lambda found: _first_found(settings, rest) if (isinstance)(found, LRNotFound) else IO(  #150 (line in Coconut source)
                            lambda: found))  #151 (line in Coconut source)



        if _coconut_match_check_0 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_found', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)




if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _respond_with(settings: StaticSettings, req: Request, pieces: Pieces, found: (_coconut.typing.Tuple[LookupResult, bool])) -> IO[Maybe[Response]]:  #156 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #156 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.tuple) and _coconut.len(found) == 2:  #156 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = found[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(LRNotFound, 0)[0] or LRNotFound) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(LRFile, 1)[0] or LRFile) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(LRFolder, 1)[0] or LRFolder):  #156 (line in Coconut source)
                    pass  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #156 (line in Coconut source)
            else:  #156 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(found, found if not _coconut.isinstance(found, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #156 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LRNotFound, 'LRNotFound', 0)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LRFile, 'LRFile', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LRFolder, 'LRFolder', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, LRFile, 'LRFile', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LRFile, 'LRFile', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, LRFolder, 'LRFolder', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #163 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LRNotFound, _coconut.typing.cast(LRNotFound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #163 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #163 (line in Coconut source)
            _coconut_case_item_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #163 (line in Coconut source)
            return IO(lambda: nothing)  #163 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #164 (line in Coconut source)
        _coconut_case_item_1 = found  #164 (line in Coconut source)
        if _coconut.bool():  #164 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #164 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #164 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #164 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_2, LRFile) or _coconut.isinstance(_coconut_case_item_2, LRFolder))  #164 (line in Coconut source)
            is_index = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #164 (line in Coconut source)
            if (settings.ssAddTrailingSlash  #165 (line in Coconut source)
                and (is_index or (isinstance)(settings.ssListing, Just))  #166 (line in Coconut source)
                and not req.rawPathInfo.endswith(b"/")):  #167 (line in Coconut source)
                return _done(_redirect(req.rawPathInfo + b"/" + req.rawQueryString))  #168 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #169 (line in Coconut source)
        _coconut_case_item_3 = found  #169 (line in Coconut source)
        if _coconut.bool():  #169 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #169 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #169 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, LRFile)  #169 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.bool) and _coconut_case_item_5 is True  #169 (line in Coconut source)
            _coconut_case_file_0 = _coconut.data_fields_tuple(_coconut.fields_of(LRFile)(_coconut_case_item_4))[0]  #169 (line in Coconut source)
            if settings.ssRedirectToIndex:  #169 (line in Coconut source)
                return ((_done)(  #175 (line in Coconut source)
                    (_redirect)(  #174 (line in Coconut source)
                    (toLazyByteString)(  #173 (line in Coconut source)
                    (encodePathSegmentsRelative)(  #172 (line in Coconut source)
                    # (relative to a path with no slash at its end, a name is next to the folder, rather than in it)
                    [*(piece.name for piece in pieces[-1:] if piece.name), _coconut_case_file_0.fileName.name])))))  #171 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #177 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #177 (line in Coconut source)
            _coconut_case_item_6 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #177 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, LRFile)  #177 (line in Coconut source)
            _coconut_case_file_1 = _coconut.data_fields_tuple(_coconut.fields_of(LRFile)(_coconut_case_item_6))[0]  #177 (line in Coconut source)
            return _serve_file(settings, req, _coconut_case_file_1)  #177 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #178 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #178 (line in Coconut source)
            _coconut_case_item_7 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #178 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, LRFolder)  #182 (line in Coconut source)
            folder = _coconut.data_fields_tuple(_coconut.fields_of(LRFolder)(_coconut_case_item_7))[0]  #182 (line in Coconut source)
            return _serve_folder(settings, pieces, folder)  #183 (line in Coconut source)


        raise _coconut.NotImplementedError  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('4 settings, req, pieces, found', {"settings": 'StaticSettings', "req": 'Request', "pieces": 'Pieces', "found": '(_coconut.typing.Tuple[LookupResult, bool])', "return": 'IO[Maybe[Response]]'})  #156 (line in Coconut source)
    def _respond_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        if not TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_temp_4 = _coconut_sentinel  #156 (line in Coconut source)
        if not _coconut_match_check_1:  #163 (line in Coconut source)
            if not TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #163 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #163 (line in Coconut source)
                if _coconut_match_args_len == 4:  #163 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[3]  #163 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #163 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #163 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, LRNotFound if TYPE_CHECKING or _coconut_type(LRNotFound) is _coconut_type else _coconut_checkable(LRNotFound)):  #163 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, LRNotFound, 'LRNotFound', 0)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #163 (line in Coconut source)
                                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                    _coconut_match_check_1 = True  #163 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #163 (line in Coconut source)
                                _coconut_match_check_1 = None  #163 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_6, LRNotFound, 'LRNotFound', 0, ())  #163 (line in Coconut source)
                if _coconut_match_check_1:  #163 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #163 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, _, (LRNotFound(), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: nothing)  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #164 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_args[0]  #164 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_args[1]  #164 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3]  #164 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #164 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_is_index = _coconut_match_temp_8[1]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_1 = True  #164 (line in Coconut source)
                if _coconut_match_check_1:  #164 (line in Coconut source)
                    _coconut_match_check_1 = False  #164 (line in Coconut source)
                    if not _coconut_match_check_1:  #164 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, LRFile if TYPE_CHECKING or _coconut_type(LRFile) is _coconut_type else _coconut_checkable(LRFile)):  #164 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_9, LRFile, 'LRFile', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #164 (line in Coconut source)
                                _coconut_match_check_1 = True  #164 (line in Coconut source)

                    if not _coconut_match_check_1:  #164 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9  #164 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, LRFolder if TYPE_CHECKING or _coconut_type(LRFolder) is _coconut_type else _coconut_checkable(LRFolder)):  #164 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_10, LRFolder, 'LRFolder', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #164 (line in Coconut source)
                                _coconut_match_check_1 = True  #164 (line in Coconut source)

                if _coconut_match_check_1:  #164 (line in Coconut source)
                    settings = _coconut_match_set_name_settings  #164 (line in Coconut source)
                    req = _coconut_match_set_name_req  #164 (line in Coconut source)
                    is_index = _coconut_match_set_name_is_index  #164 (line in Coconut source)
                    if (settings.ssAddTrailingSlash  #165 (line in Coconut source)
                        and (is_index or (isinstance)(settings.ssListing, Just))  #166 (line in Coconut source)
                        and not req.rawPathInfo.endswith(b"/")):  #167 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #164 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(settings, req, _, (LRFile(_) or LRFolder(_), is_index) if (settings.ssAddTrailingSlash and (is_index or settings.ssListing `isinstance` Just) and not req.rawPathInfo.endswith(b"/")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)

                        return _coconut_tail_call_of(_done)(_redirect(req.rawPathInfo + b"/" + req.rawQueryString))  #168 (line in Coconut source)
                    else:  #164 (line in Coconut source)
                        _coconut_match_check_1 = False  #164 (line in Coconut source)
                        if not TYPE_CHECKING:  #164 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #169 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("pieces" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_args[0]  #169 (line in Coconut source)
                    _coconut_match_set_name_pieces = _coconut_match_args[2]  #169 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3]  #169 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2) and (_coconut_match_temp_11[1] is True):  #169 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #169 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_12 or _coconut.isinstance(_coconut_match_temp_12, LRFile if TYPE_CHECKING or _coconut_type(LRFile) is _coconut_type else _coconut_checkable(LRFile))):  #169 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, LRFile, 'LRFile', 1) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #169 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #169 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_13[0]  #169 (line in Coconut source)
                                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                                    _coconut_match_check_1 = True  #169 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #169 (line in Coconut source)
                                _coconut_match_check_1 = None  #169 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_12, LRFile, 'LRFile', 1, ())  #169 (line in Coconut source)
                if _coconut_match_check_1:  #169 (line in Coconut source)
                    settings = _coconut_match_set_name_settings  #169 (line in Coconut source)
                    pieces = _coconut_match_set_name_pieces  #169 (line in Coconut source)
                    file = _coconut_match_set_name_file  #169 (line in Coconut source)
                    if settings.ssRedirectToIndex:  #169 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #169 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(settings, _, pieces, (LRFile(file), True) if settings.ssRedirectToIndex)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)

                        return _coconut_tail_call_of((_done))(  #175 (line in Coconut source)
                            (_redirect)(  #174 (line in Coconut source)
                            (toLazyByteString)(  #173 (line in Coconut source)
                            (encodePathSegmentsRelative)(  #172 (line in Coconut source)
                            [*(piece.name for piece in pieces[-1:] if piece.name), file.fileName.name]))))  #171 (line in Coconut source)
                    else:  #169 (line in Coconut source)
                        _coconut_match_check_1 = False  #169 (line in Coconut source)
                        if not TYPE_CHECKING:  #169 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #177 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_args[0]  #177 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_args[1]  #177 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3]  #177 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2):  #177 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #177 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_15 or _coconut.isinstance(_coconut_match_temp_15, LRFile if TYPE_CHECKING or _coconut_type(LRFile) is _coconut_type else _coconut_checkable(LRFile))):  #177 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, LRFile, 'LRFile', 1) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #177 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #177 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_16[0]  #177 (line in Coconut source)
                                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                    _coconut_match_check_1 = True  #177 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #177 (line in Coconut source)
                                _coconut_match_check_1 = None  #177 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_15, LRFile, 'LRFile', 1, ())  #177 (line in Coconut source)
                if _coconut_match_check_1:  #177 (line in Coconut source)
                    settings = _coconut_match_set_name_settings  #177 (line in Coconut source)
                    req = _coconut_match_set_name_req  #177 (line in Coconut source)
                    file = _coconut_match_set_name_file  #177 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #177 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(settings, req, _, (LRFile(file), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)

                    return _coconut_tail_call_of(_serve_file)(settings, req, file)  #177 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #178 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("pieces" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_args[0]  #178 (line in Coconut source)
                    _coconut_match_set_name_pieces = _coconut_match_args[2]  #178 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3]  #178 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #178 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #178 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_18 or  #178 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_18, LRFolder if TYPE_CHECKING or _coconut_type(LRFolder) is _coconut_type else _coconut_checkable(LRFolder))):  #182 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, LRFolder, 'LRFolder', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #178 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #178 (line in Coconut source)
                                _coconut_match_set_name_folder = _coconut_match_temp_19[0]  #178 (line in Coconut source)
                                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                    _coconut_match_check_1 = True  #178 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #178 (line in Coconut source)
                                _coconut_match_check_1 = None  #178 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, LRFolder, 'LRFolder', 1, ())  #178 (line in Coconut source)
                if _coconut_match_check_1:  #178 (line in Coconut source)
                    settings = _coconut_match_set_name_settings  #178 (line in Coconut source)
                    pieces = _coconut_match_set_name_pieces  #178 (line in Coconut source)
                    folder = _coconut_match_set_name_folder  #178 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #178 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(settings, _, pieces, (LRFolder(folder), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)

                    return _coconut_tail_call_of(_serve_folder)(settings, pieces, folder)  #183 (line in Coconut source)



        if not _coconut_match_check_1:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _respond_with', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #156 (line in Coconut source)




@_coconut_tco  #186 (line in Coconut source)
def _serve_folder(  #186 (line in Coconut source)
    settings: StaticSettings,  #187 (line in Coconut source)
    pieces: Pieces,  #188 (line in Coconut source)
    folder: Folder  #189 (line in Coconut source)
    ) -> IO[Maybe[Response]]:  #190 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #190 (line in Coconut source)
        _done(_plain(status403, b"Directory listings disabled")),  #191 (line in Coconut source)
        lambda listing: fmap(  #192 (line in Coconut source)
            lambda page: Just(responseLBS(  #193 (line in Coconut source)
                status200,  #194 (line in Coconut source)
                [(hContentType, b"text/html; charset=utf-8"),],  #195 (line in Coconut source)
                page if (_coconut.isinstance)(page, bytes) else toLazyByteString(page))),  #196 (line in Coconut source)
            listing(pieces, folder)),  #198 (line in Coconut source)
        settings.ssListing)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve_folder)  #186 (line in Coconut source)


@do  #204 (line in Coconut source)
@_coconut_lazy_annotated  #205 (line in Coconut source)
async def _serve_file(  #205 (line in Coconut source)
    settings: StaticSettings,  #206 (line in Coconut source)
    req: Request,  #207 (line in Coconut source)
    file: File  #208 (line in Coconut source)
    ) -> IO[Maybe[Response]]:  #209 (line in Coconut source)
    etag = await (file.fileGetHash if settings.ssUseHash else IO(lambda: nothing))  #210 (line in Coconut source)
    headers, has_it = _validated(req, file.fileGetModified, etag)  #211 (line in Coconut source)
    if has_it:  #212 (line in Coconut source)
        return _done(responseLBS(status304, headers, b""))  #213 (line in Coconut source)
    mime_type = await settings.ssGetMimeType(file)  #214 (line in Coconut source)
    return _done(file.fileToResponse(  #215 (line in Coconut source)
        status200,  #216 (line in Coconut source)
        [(hContentType, mime_type), *_cache_headers(settings.ssMaxAge), *headers]))  #217 (line in Coconut source)



if TYPE_CHECKING:  #221 (line in Coconut source)
    def _validated(req: Request, modified: Maybe[int], etag: Maybe[bytes]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Header], bool]):  #221 (line in Coconut source)
        """The header that a browser can ask about next time, and whether what it has already is the same."""  #221 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        if _coconut.isinstance(etag, Just):  #224 (line in Coconut source)
            _coconut_case_etag_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(etag))[0]  #224 (line in Coconut source)
            return ([(hETag, b'"' + _coconut_case_etag_0 + b'"'),],  #225 (line in Coconut source)
                maybe(  #226 (line in Coconut source)
                    False,  #227 (line in Coconut source)
                    lambda given: _coconut_case_etag_0 in _tags(given),  #228 (line in Coconut source)
                    lookup(hIfNoneMatch, req.requestHeaders)))  #229 (line in Coconut source)
        if _coconut.isinstance(modified, Just):  #232 (line in Coconut source)
            seconds = _coconut.data_fields_tuple(_coconut.fields_of(Just)(modified))[0]  #232 (line in Coconut source)
            return ([(hLastModified, _email.formatdate(seconds, usegmt=True).encode()),],  #233 (line in Coconut source)
                maybe(  #234 (line in Coconut source)
                    False,  #235 (line in Coconut source)
                    lambda given: _seconds_of(given) == seconds,  #236 (line in Coconut source)
                    lookup(hIfModifiedSince, req.requestHeaders)))  #237 (line in Coconut source)
        return ([], False)  #240 (line in Coconut source)


else:  #221 (line in Coconut source)
    @_coconut_match_params('3 req, modified, etag', {"req": 'Request', "modified": 'Maybe[int]', "etag": 'Maybe[bytes]', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[Header], bool])'})  #221 (line in Coconut source)
    def _validated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)
        """The header that a browser can ask about next time, and whether what it has already is the same."""  #221 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("req" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #224 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_etag = _coconut_match_temp_21[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_2 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #224 (line in Coconut source)
                        _coconut_match_check_2 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, Just, 'Just', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                req = _coconut_match_set_name_req  #224 (line in Coconut source)
                etag = _coconut_match_set_name_etag  #224 (line in Coconut source)

                return ([(hETag, b'"' + etag + b'"'),],  #225 (line in Coconut source)
                    maybe(  #226 (line in Coconut source)
                        False,  #227 (line in Coconut source)
                        lambda given: etag in _tags(given),  #228 (line in Coconut source)
                        lookup(hIfNoneMatch, req.requestHeaders)))  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("req" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #232 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_23[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_2 = True  #232 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #232 (line in Coconut source)
                        _coconut_match_check_2 = None  #232 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, Just, 'Just', 1, ())  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                req = _coconut_match_set_name_req  #232 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #232 (line in Coconut source)

                return ([(hLastModified, _email.formatdate(seconds, usegmt=True).encode()),],  #233 (line in Coconut source)
                    maybe(  #234 (line in Coconut source)
                        False,  #235 (line in Coconut source)
                        lambda given: _seconds_of(given) == seconds,  #236 (line in Coconut source)
                        lookup(hIfModifiedSince, req.requestHeaders)))  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #240 (line in Coconut source)
            if _coconut_match_args_len == 3:  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)

                return ([], False)  #240 (line in Coconut source)



        if not _coconut_match_check_2:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _validated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #221 (line in Coconut source)




def _tags(given: bytes) -> _coconut.typing.Sequence[bytes]:  #243 (line in Coconut source)
    return [tag.strip().removeprefix(b"W/").strip(b'"') for tag in given.split(b",")]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tags)  #243 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _seconds_of(date: bytes) -> _coconut.typing.Optional[float]:  #248 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(lambda: _email.parsedate_to_datetime(date.decode("latin-1")).timestamp())  #249 (line in Coconut source)
        .handle((TypeError, ValueError, IndexError, OverflowError), const(None))  #250 (line in Coconut source)
        .unwrap)()  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds_of)  #248 (line in Coconut source)


if TYPE_CHECKING:  #255 (line in Coconut source)
    def _cache_headers(max_age: MaxAge) -> _coconut.typing.Sequence[Header]:  #255 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #255 (line in Coconut source)
            if _coconut.isinstance(max_age, _coconut.unhandled_data_type(NoMaxAge, 0)[0] or NoMaxAge) or _coconut.isinstance(max_age, _coconut.unhandled_data_type(MaxAgeSeconds, 1)[0] or MaxAgeSeconds) or _coconut.isinstance(max_age, _coconut.unhandled_data_type(MaxAgeForever, 0)[0] or MaxAgeForever) or _coconut.isinstance(max_age, _coconut.unhandled_data_type(NoStore, 0)[0] or NoStore) or _coconut.isinstance(max_age, _coconut.unhandled_data_type(NoCache, 0)[0] or NoCache):  #255 (line in Coconut source)
                pass  #255 (line in Coconut source)
            else:  #255 (line in Coconut source)
                _coconut.match_must_be_total(max_age)  #255 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, NoMaxAge, 'NoMaxAge', 0)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, MaxAgeSeconds, 'MaxAgeSeconds', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, MaxAgeForever, 'MaxAgeForever', 0)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, NoStore, 'NoStore', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, NoCache, 'NoCache', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NoMaxAge, _coconut.typing.cast(NoMaxAge, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #257 (line in Coconut source)
        if _coconut.is_instance(max_age, _coconut_case_instance_1):  #257 (line in Coconut source)
            return []  #257 (line in Coconut source)
        if _coconut.isinstance(max_age, MaxAgeSeconds):  #258 (line in Coconut source)
            seconds = _coconut.data_fields_tuple(_coconut.fields_of(MaxAgeSeconds)(max_age))[0]  #258 (line in Coconut source)
            return [(hCacheControl, f"public, max-age={seconds}".encode()),]  #259 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(MaxAgeForever, _coconut.typing.cast(MaxAgeForever, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #261 (line in Coconut source)
        if _coconut.is_instance(max_age, _coconut_case_instance_2):  #261 (line in Coconut source)
            return [(hCacheControl, b"public, max-age=31536000"),]  #261 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(NoStore, _coconut.typing.cast(NoStore, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
        if _coconut.is_instance(max_age, _coconut_case_instance_3):  #262 (line in Coconut source)
            return [(hCacheControl, b"no-store"),]  #262 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(NoCache, _coconut.typing.cast(NoCache, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
        if _coconut.is_instance(max_age, _coconut_case_instance_4):  #263 (line in Coconut source)
            return [(hCacheControl, b"no-cache"),]  #263 (line in Coconut source)


        # the pictures in WaiAppStatic.Listing's pages, from the wai-app-static package
        raise _coconut.NotImplementedError  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    @_coconut_match_params('1 max_age', {"max_age": 'MaxAge', "return": '_coconut.typing.Sequence[Header]'})  #255 (line in Coconut source)
    def _cache_headers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        if not _coconut_match_check_3:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, NoMaxAge if TYPE_CHECKING or _coconut_type(NoMaxAge) is _coconut_type else _coconut_checkable(NoMaxAge)):  #257 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, NoMaxAge, 'NoMaxAge', 0)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_3 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #257 (line in Coconut source)
                        _coconut_match_check_3 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_24, NoMaxAge, 'NoMaxAge', 0, ())  #257 (line in Coconut source)
            if _coconut_match_check_3:  #257 (line in Coconut source)

                return []  #257 (line in Coconut source)

        if not _coconut_match_check_3:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, MaxAgeSeconds if TYPE_CHECKING or _coconut_type(MaxAgeSeconds) is _coconut_type else _coconut_checkable(MaxAgeSeconds)):  #258 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, MaxAgeSeconds, 'MaxAgeSeconds', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_27[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_3 = True  #258 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #258 (line in Coconut source)
                        _coconut_match_check_3 = None  #258 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, MaxAgeSeconds, 'MaxAgeSeconds', 1, ())  #258 (line in Coconut source)
            if _coconut_match_check_3:  #258 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #258 (line in Coconut source)

                return [(hCacheControl, f"public, max-age={seconds}".encode()),]  #259 (line in Coconut source)

        if not _coconut_match_check_3:  #261 (line in Coconut source)
            if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, MaxAgeForever if TYPE_CHECKING or _coconut_type(MaxAgeForever) is _coconut_type else _coconut_checkable(MaxAgeForever)):  #261 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, MaxAgeForever, 'MaxAgeForever', 0)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_3 = True  #261 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #261 (line in Coconut source)
                        _coconut_match_check_3 = None  #261 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_28, MaxAgeForever, 'MaxAgeForever', 0, ())  #261 (line in Coconut source)
            if _coconut_match_check_3:  #261 (line in Coconut source)

                return [(hCacheControl, b"public, max-age=31536000"),]  #261 (line in Coconut source)

        if not _coconut_match_check_3:  #262 (line in Coconut source)
            if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, NoStore if TYPE_CHECKING or _coconut_type(NoStore) is _coconut_type else _coconut_checkable(NoStore)):  #262 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NoStore, 'NoStore', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_3 = True  #262 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #262 (line in Coconut source)
                        _coconut_match_check_3 = None  #262 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_30, NoStore, 'NoStore', 0, ())  #262 (line in Coconut source)
            if _coconut_match_check_3:  #262 (line in Coconut source)

                return [(hCacheControl, b"no-store"),]  #262 (line in Coconut source)

        if not _coconut_match_check_3:  #263 (line in Coconut source)
            if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, NoCache if TYPE_CHECKING or _coconut_type(NoCache) is _coconut_type else _coconut_checkable(NoCache)):  #263 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, NoCache, 'NoCache', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_3 = True  #263 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #263 (line in Coconut source)
                        _coconut_match_check_3 = None  #263 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_32, NoCache, 'NoCache', 0, ())  #263 (line in Coconut source)
            if _coconut_match_check_3:  #263 (line in Coconut source)

                return [(hCacheControl, b"no-cache"),]  #263 (line in Coconut source)




        if not _coconut_match_check_3:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cache_headers', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #255 (line in Coconut source)




_ICONS = frozendict({  #267 (line in Coconut source)
    "folder.png": _base64.b64decode("""
    iVBORw0KGgoAAAANSUhEUgAAABQAAAARCAYAAADdRIy+AAAABHNCSVQICAgIfAhkiAAAAAlwSFlzAAAGBwAA
    BgcB33z5UwAAABl0RVh0U29mdHdhcmUAd3d3Lmlua3NjYXBlLm9yZ5vuPBoAAAARdEVYdFRpdGxlAEZvbGRl
    ciBJY29uXjg7WQAAABR0RVh0QXV0aG9yAEpha3ViIFN0ZWluZXLm+/cvAAAAIXRFWHRTb3VyY2UAaHR0cDov
    L2ppbW1hYy5tdXNpY2hhbGwuY3ppZuNeAAAASXRFWHRDb3B5cmlnaHQAUHVibGljIERvbWFpbiBodHRwOi8v
    Y3JlYXRpdmVjb21tb25zLm9yZy9saWNlbnNlcy9wdWJsaWNkb21haW4vWcP+ygAAAjlJREFUOI2VlLFuFDEQ
    hr/x7t4lkAOEFCGlSR9RgKDjFZBoqKh5FESRJkKK8ggp6ChJQ8kLgISQgkQUHYiCZC/c7toeeyguuVxyAY6R
    XNiyvxn//9hiZmxvb79dXV29q6rknDEzzIycM3Vdfx0Oh482NzeNBaIEGAwGN81szXuPqqKqpJTIOVOW5Q1V
    3QA+Lgzsui465+i6bg4oIiuDweD11tbWkXNORAQRwTlHXdffDw8Pn+7s7NgFoPdeq6rirMIYIymlKRTYqOua
    oigoioKyLKmqClX9FmNcAU4uA0NVVXwZXSOVtyY6YpgzssxIl0GyICq44FDu3G7WH+4+e7nXjZswGv6on5cA
    bdvGpaUlUn+N+w/u0fg0o4rM6STnS33gsQH10Wj45sVjO9MwqCpV1eN4HBl7XUT/afiYKTQ1AA4gToJevyJo
    /i+YJiMbBM3nwK7rNKVEr99H8+LAoJk2JHql0AX9BTNtoymRrcD+0b7ZICVDc0bTZHPhHE0bx1Og9z60EUyK
    iwezkZJNHDfIZlcmFIGTJtRTYAghdVEopCToJHPKC700AMxg3MaTKTDGGLpUUiQhXmgZsD9MZte7mGh8HM1e
    mdZ6VAoOu4w5B1xRtAE+Kt14NAJwIrLsvXcNA6IJQTNBbW5ENWKaH5qMo+Mm/jz4cCAiyyUQ9/f3d9P66Imr
    3xeWs0xMODXAJqZMqxMQJh8EAtEt77fj5tPnvVfvgCh2apuIXAeWgWL+Yn+NBLRmNgb4DWJAqxV9fs6eAAAA
    AElFTkSuQmCC
    """),  #284 (line in Coconut source)
    "haskell.png": _base64.b64decode("""
    iVBORw0KGgoAAAANSUhEUgAAABAAAAAMCAYAAABr5z2BAAAAAXNSR0IArs4c6QAAAAZiS0dEAP8A/wD/oL2n
    kwAAAAlwSFlzAAAN1wAADdcBQiibeAAAAAd0SU1FB9sBFA4nKcTfqDcAAAAZdEVYdENvbW1lbnQAQ3JlYXRl
    ZCB3aXRoIEdJTVBXgQ4XAAACBklEQVQoz4WRTUiTARjHf3t1azVbLMp9sM3EucvY2BqlIDPUg4LBjNaHXQSh
    BjsMokC6V1AgpdUQu1nECGll64MOBhseQsYM9bJKo0ltYtRKbQ73vh2sDZHsOf0Pz/Pj9zyPrH/ggZRfK6DR
    7Ob4sVbC0RgANouJtiYX/6tKk1nLYGgUAL1uH4X1dSYSs8Qmp6mrMXDAqN0WIPi8LTjt9QCEhiN4WxrYU7WL
    oigyODJGURS3BcgkSZI+f1mix3+ZfL6A22nlVHc71+9uWHV3HuFo6yGy375vGVbIKzcAAI+exrhxKwzAheBp
    3meXmEjMUiEIXOvrZWZujp8rq5sAapWqDJAkifN9AySmUuxU7uDOzYtcGQqTW16l1qjjUuAk6eziJoBSrkD4
    524yWSnPL2R4PfGWGm311i/8DU+exUlMpQAInO1ibPwNueWy8sMXcdz2etKZxdIqapVqwyCT/UpoOAKAy2FF
    Z9IST8wA0OE5iEZdRVEUuX0/isfpoNFho9Fhw2W1IEiSxNX+e/zKr6FUKggGTjAUfg6AWb+fXl8H/jOdAHxc
    yPAqnsRiNGAxGjDpqxEi0TjJP+r+3i6isUlyP1YQBBnBHi9yeQUNDiuew3YARl/GmU9nyjdIvftEW7MbzV41
    zR4nI4/HaXLbsFnM1Jn1pcZzvnYAxKJIcvYDtSYdAL8BNKG6SA8DtB4AAAAASUVORK5CYII=
    """)})  #297 (line in Coconut source)


__all__ = [  #301 (line in Coconut source)
    "staticApp",  #302 (line in Coconut source)
    "defaultWebAppSettings",  #303 (line in Coconut source)
    "webAppSettingsWithLookup",  #304 (line in Coconut source)
    "defaultFileServerSettings",  #305 (line in Coconut source)
    "embeddedSettings",  #306 (line in Coconut source)
    "StaticSettings"]  #307 (line in Coconut source)
