#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17d8b79a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/HTTP/Conduit.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Conduit (from the http-conduit package): Network.HTTP.Client,
with bodies that are conduits.

    # saving something without having all of it in memory
    runResourceT(http(parseRequest_("https://example.com/big"), manager) `bind` (res => (
        runConduit(res.responseBody .| sinkFile("big"))
    )))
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import liftIO  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runInternalState  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import withInternalState  #16 (line in Coconut source)
from prelude.Data.Conduit import Source  #23 (line in Coconut source)
from prelude.Data.Conduit import sealConduitT  #23 (line in Coconut source)
from prelude.Data.Conduit import unconsM  #23 (line in Coconut source)
from prelude.Data.Conduit.Combinators import repeatWhileM  #24 (line in Coconut source)
from prelude.Data.IORef import newIORef  #25 (line in Coconut source)
from prelude.Data.IORef import readIORef  #25 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #25 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.HTTP.Client")  # type: ignore  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Network.HTTP.Client import *  # type: ignore  # NOQA (re-exported)  #26 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Network.HTTP.Client import BodyReader  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import GivesPopper  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyStream  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyStreamChunked  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import brRead  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrlThrow  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import responseClose  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import responseOpen  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import withManager  #27 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import createCookieJar  #41 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import destroyCookieJar  #41 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import mkManagerSettings  #42 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import tlsManagerSettings  #42 (line in Coconut source)
import prelude.Network.HTTP.Client as _Client  #43 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBody as _RequestBody  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def bodyReaderSource(reader: BodyReader) -> Source[bytes]:  #47 (line in Coconut source)
    """
    bodyReaderSource :: MonadIO m => BodyReader -> ConduitT i ByteString m ()
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(repeatWhileM)(liftIO(brRead(reader)), bool)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyReaderSource)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def http(req: Request, manager: Manager) -> T.Any:  #54 (line in Coconut source)
    """
    http :: MonadResource m => Request -> Manager -> m (Response (ConduitT i ByteString m ()))
    -- the response is closed at the end of the ResourceT
    """  #58 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(bodyReaderSource, res)) for [_coconut_wildcard, res] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #60 (line in Coconut source)
    else:  #59 (line in Coconut source)
        @_coconut_tco  #59 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #59 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_set_name_res = _coconut.unmatched  #59 (line in Coconut source)
                res = _coconut.unmatched  #60 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, res))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, res))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            _coconut_match_set_name_res = _coconut_match_temp_0[1]  #59 (line in Coconut source)
            if _coconut_match_kwargs:  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, res))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            res = _coconut_match_set_name_res  #59 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #59 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, res))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(bodyReaderSource, res)  #60 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(  #59 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(fmap(bodyReaderSource, res)) for [_coconut_wildcard, res] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #60 (line in Coconut source)
        allocate(responseOpen(req, manager), responseClose))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(http)  #54 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def simpleHttp(url: str) -> IO[bytes]:  #65 (line in Coconut source)
    """
    simpleHttp :: MonadIO m => String -> m ByteString
    -- throws an HttpExceptionRequest unless the status is one of success
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(withManager)(tlsManagerSettings, lambda manager:  #70 (line in Coconut source)
        ((bind)(  #72 (line in Coconut source)
        asTypeOf(parseUrlThrow(url), _an_io),  #71 (line in Coconut source)
        (lambda req: fmap(((lambda _coconut_obj: _coconut_obj.responseBody) if TYPE_CHECKING else _coconut.operator.attrgetter("responseBody")), httpLbs(req, manager))))))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleHttp)  #65 (line in Coconut source)


_an_io: IO[T.Any] = IO.__pure__(())  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


# Conduits as the bodies of requests:


def _gives_source(source: Source[bytes]) -> GivesPopper:  #82 (line in Coconut source)
    """Runs the source a piece at a time, as the request asks for more."""  #83 (line in Coconut source)
    return lambda needs: runResourceT(withInternalState(lambda state:  #84 (line in Coconut source)
        ((bind)(newIORef(sealConduitT(source)), (lambda ref: needs(_pop_source(state, ref)))))))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gives_source)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _pop_source(state: InternalState, ref: T.Any) -> Popper:  #89 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readIORef(ref), (lambda sealed: ((bind)(  #90 (line in Coconut source)
        runInternalState(unconsM(sealed), state),  #91 (line in Coconut source)
        _coconut_partial(maybe, IO.__pure__(b""), _coconut_partial(_popped, state, ref))))))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop_source)  #89 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def _popped(state: InternalState, ref: T.Any, found: (_coconut.typing.Tuple[bytes, T.Any])) -> Popper:  #96 (line in Coconut source)
        """The piece that came next, once what's after it is put back."""  #96 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #96 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.tuple) and _coconut.len(found) == 2:  #96 (line in Coconut source)
                pass  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(found, found if not _coconut.isinstance(found, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #96 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #100 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2:  #100 (line in Coconut source)
            piece = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            rest = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            return (bind)(writeIORef(ref, rest),  #101 (line in Coconut source)
                (lambda _: IO.__pure__(piece) if piece else _pop_source(state, ref)))  #102 (line in Coconut source)


        raise _coconut.NotImplementedError  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('3 state, ref, found', {"state": 'InternalState', "ref": 'T.Any', "found": '(_coconut.typing.Tuple[bytes, T.Any])', "return": 'Popper'})  #96 (line in Coconut source)
    def _popped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """The piece that came next, once what's after it is put back."""  #96 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        # (an empty piece would be the end)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs) and ("ref" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_args[1]  #100 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #100 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #100 (line in Coconut source)
                    _coconut_match_set_name_piece = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                state = _coconut_match_set_name_state  #100 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #100 (line in Coconut source)
                piece = _coconut_match_set_name_piece  #100 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #100 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #100 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(state, ref, (piece, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)

                return _coconut_tail_call_of((bind))(writeIORef(ref, rest),  #101 (line in Coconut source)
                    (lambda _: IO.__pure__(piece) if piece else _pop_source(state, ref)))  #102 (line in Coconut source)



        if _coconut_match_check_0 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _popped', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




@_coconut_tco  #106 (line in Coconut source)
def requestBodySource(size: int, source: Source[bytes]) -> _RequestBody:  #106 (line in Coconut source)
    """
    requestBodySource :: Int64 -> ConduitT () ByteString (ResourceT IO) () -> RequestBody
    -- given how long it is
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(RequestBodyStream)(size, _gives_source(source))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestBodySource)  #106 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def requestBodySourceChunked(source: Source[bytes]) -> _RequestBody:  #114 (line in Coconut source)
    """
    requestBodySourceChunked :: ConduitT () ByteString (ResourceT IO) () -> RequestBody
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(RequestBodyStreamChunked)(_gives_source(source))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestBodySourceChunked)  #114 (line in Coconut source)


requestBodySourceIO = requestBodySource  #121 (line in Coconut source)
requestBodySourceChunkedIO = requestBodySourceChunked  #122 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "bodyReaderSource",  #126 (line in Coconut source)
    "http",  #127 (line in Coconut source)
    "simpleHttp",  #128 (line in Coconut source)
    "requestBodySource",  #129 (line in Coconut source)
    "requestBodySourceChunked",  #130 (line in Coconut source)
    "requestBodySourceIO",  #131 (line in Coconut source)
    "requestBodySourceChunkedIO",  #132 (line in Coconut source)
    "createCookieJar",  #133 (line in Coconut source)
    "destroyCookieJar",  #134 (line in Coconut source)
    "mkManagerSettings",  #135 (line in Coconut source)
    "tlsManagerSettings"]  #136 (line in Coconut source)
__all__.extend(_Client.__all__)  # NOQA (re-exported; pyright reads this form)  #138 (line in Coconut source)
