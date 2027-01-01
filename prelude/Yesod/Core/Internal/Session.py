#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcfad89ae

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Yesod/Core/Internal/Session.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Internal.Session: sessions that are kept in the client's cookies,
encrypted so that it can neither read nor change them, in the same format as
Haskell's.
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



from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import either  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.AutoUpdate import UpdateSettings  #11 (line in Coconut source)
from prelude.Control.AutoUpdate import mkAutoUpdate  #11 (line in Coconut source)
from prelude.Data.Serialize.Get import Get  #12 (line in Coconut source)
from prelude.Data.Serialize.Get import runGet  #12 (line in Coconut source)
from prelude.Data.Serialize import get  #13 (line in Coconut source)
from prelude.Data.Serialize import put  #13 (line in Coconut source)
from prelude.Data.Serialize.Put import runPut  #14 (line in Coconut source)
from prelude.Data.Serialize.Put import putByteString  #14 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #15 (line in Coconut source)
from prelude.Web.ClientSession import IV  #16 (line in Coconut source)
from prelude.Web.ClientSession import Key  #16 (line in Coconut source)
from prelude.Web.ClientSession import decrypt  #16 (line in Coconut source)
from prelude.Web.ClientSession import encrypt  #16 (line in Coconut source)
from prelude.Yesod.Core.Internal.Util import getTime  #17 (line in Coconut source)
from prelude.Yesod.Core.Internal.Util import putTime  #17 (line in Coconut source)
from prelude.Yesod.Core.Types import ClientSessionDateCache  #18 (line in Coconut source)
from prelude.Yesod.Core.Types import SessionMap  #18 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def encodeClientSession(  #21 (line in Coconut source)
    key: Key,  #22 (line in Coconut source)
    iv: IV,  #23 (line in Coconut source)
    date: ClientSessionDateCache,  #24 (line in Coconut source)
    rhost: bytes,  #25 (line in Coconut source)
    session: SessionMap  #26 (line in Coconut source)
    ) -> bytes:  #27 (line in Coconut source)
    """
    encodeClientSession :: Key -> IV -> ClientSessionDateCache -> ByteString -> SessionMap -> ByteString
    -- the value of a cookie, given when it expires and the client's address
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(encrypt)(  #32 (line in Coconut source)
        key,  #33 (line in Coconut source)
        iv,  #34 (line in Coconut source)
        runPut((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #35 (line in Coconut source)
            putByteString(date.csdcExpiresSerialized),  #36 (line in Coconut source)
            put(rhost)),  #37 (line in Coconut source)
            put(sorted(session.items())))))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeClientSession)  #21 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    _Pairs = _coconut.TypeAliasType("_Pairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _Pairs = _coconut_type_alias('_Pairs', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]', _coconut.globals())  #43 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    _Cookie = _coconut.TypeAliasType("_Cookie", '(_coconut.typing.Tuple[UTCTime, bytes, _Pairs])')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _Cookie = _coconut_type_alias('_Cookie', '(_coconut.typing.Tuple[UTCTime, bytes, _Pairs])', _coconut.globals())  #44 (line in Coconut source)



@do  #47 (line in Coconut source)
@_coconut_lazy_annotated  #48 (line in Coconut source)
async def _get_cookie() -> Get[_Cookie]:  #48 (line in Coconut source)
    expires = await getTime  #49 (line in Coconut source)
    rhost = await get(bytes)  #50 (line in Coconut source)
    session = await get(_Pairs)  #51 (line in Coconut source)
    return Get.__pure__((expires, rhost, session))  #52 (line in Coconut source)



@_coconut_tco  #55 (line in Coconut source)
def decodeClientSession(  #55 (line in Coconut source)
    key: Key,  #56 (line in Coconut source)
    date: ClientSessionDateCache,  #57 (line in Coconut source)
    rhost: bytes,  #58 (line in Coconut source)
    encrypted: bytes  #59 (line in Coconut source)
    ) -> Maybe[SessionMap]:  #60 (line in Coconut source)
    """
    decodeClientSession :: Key -> ClientSessionDateCache -> ByteString -> ByteString -> Maybe SessionMap
    -- Nothing if it has expired, or if it was made by someone else
    """  #64 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_lambda_0 = (  #68 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #67 (line in Coconut source)
            Just(frozendict(session))  #68 (line in Coconut source)
            if expires > date.csdcNow and its_host == rhost  #69 (line in Coconut source)
            else nothing)) for  #70 (line in Coconut source)
            [expires, its_host, session] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #67 (line in Coconut source)
    else:  #65 (line in Coconut source)
        @_coconut_tco  #65 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #65 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_set_name_expires = _coconut.unmatched  #65 (line in Coconut source)
                _coconut_match_set_name_its_host = _coconut.unmatched  #65 (line in Coconut source)
                _coconut_match_set_name_session = _coconut.unmatched  #65 (line in Coconut source)
                expires = _coconut.unmatched  #65 (line in Coconut source)
                its_host = _coconut.unmatched  #65 (line in Coconut source)
                session = _coconut.unmatched  #65 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((expires, its_host, session))', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #65 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((expires, its_host, session))', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
            _coconut_match_set_name_expires = _coconut_match_temp_0[0]  #65 (line in Coconut source)
            _coconut_match_set_name_its_host = _coconut_match_temp_0[1]  #65 (line in Coconut source)
            _coconut_match_set_name_session = _coconut_match_temp_0[2]  #65 (line in Coconut source)
            if _coconut_match_kwargs:  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((expires, its_host, session))', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
            expires = _coconut_match_set_name_expires  #65 (line in Coconut source)
            its_host = _coconut_match_set_name_its_host  #65 (line in Coconut source)
            session = _coconut_match_set_name_session  #65 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #65 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((expires, its_host, session))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)
            if expires > date.csdcNow and its_host == rhost:  #69 (line in Coconut source)
                return _coconut_tail_call_of(Just)(frozendict(session))  #68 (line in Coconut source)
            return nothing  #69 (line in Coconut source)

    return _coconut_tail_call_of(decrypt(key, encrypted).__bind__(  #65 (line in Coconut source)
        _coconut_base_compose(_coconut_partial(runGet, _get_cookie()), (_coconut_partial(either, const(nothing), Just), 0, False))  #66 (line in Coconut source)
        ).__bind__)(((lambda _coconut_lambda_arg_0: ([((  #67 (line in Coconut source)
        Just(frozendict(session))  #68 (line in Coconut source)
        if expires > date.csdcNow and its_host == rhost  #69 (line in Coconut source)
        else nothing)) for  #70 (line in Coconut source)
        [expires, its_host, session] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeClientSession)  #55 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def clientSessionDateCacher(  #74 (line in Coconut source)
    validity: float  #75 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[IO[ClientSessionDateCache], IO[Unit]])]:  #76 (line in Coconut source)
    """
    clientSessionDateCacher :: NominalDiffTime -> IO (IO ClientSessionDateCache, IO ())
    -- what gives the time and when a session that's used now expires, which
    --  are only worked out every ten seconds (and something that does nothing)
    """  #81 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def _coconut_where_updated_0(now: UTCTime) -> ClientSessionDateCache:  #85 (line in Coconut source)
        _coconut_where_expires_0 = addUTCTime(validity, now)  #87 (line in Coconut source)


        return _coconut_tail_call_of(ClientSessionDateCache)(now, _coconut_where_expires_0, runPut(putTime(_coconut_where_expires_0)))  #86 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_updated_0, None, lambda: {"UTCTime": lambda: UTCTime, "ClientSessionDateCache": lambda: ClientSessionDateCache})  #85 (line in Coconut source)


    return _coconut_tail_call_of(mkAutoUpdate(UpdateSettings(getCurrentTime.__fmap__(_coconut_where_updated_0), 10000000)).__fmap__)(  #82 (line in Coconut source)
        lambda get_date: (get_date, IO.__pure__(())))  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientSessionDateCacher)  #74 (line in Coconut source)


__all__ = [  #90 (line in Coconut source)
    "ClientSessionDateCache",  #91 (line in Coconut source)
    "clientSessionDateCacher",  #92 (line in Coconut source)
    "decodeClientSession",  #93 (line in Coconut source)
    "encodeClientSession"]  #94 (line in Coconut source)
