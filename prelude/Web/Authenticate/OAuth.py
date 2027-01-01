#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4fbc490

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Web/Authenticate/OAuth.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.Authenticate.OAuth (the authenticate-oauth package): OAuth 1.0a, for
clients, and for servers that check what they're sent.

    app = newOAuth._replace(
        oauthRequestUri="https://api.example.com/oauth/request_token",
        oauthAuthorizeUri="https://api.example.com/oauth/authorize",
        oauthAccessTokenUri="https://api.example.com/oauth/access_token",
        oauthConsumerKey=b"key",
        oauthConsumerSecret=b"secret",
    )

    @do
    async def main(manager: Manager) -> IO[Unit]:
        temporary = await getTemporaryCredential(app, manager)
        await putStrLn("Go to " + authorizeUrl(app, temporary))
        code = await getLine
        cred = await getAccessToken(app, injectVerifier(code.encode(), temporary), manager)
        req = await signOAuth(app, cred, parseRequest_("https://api.example.com/me"))
        res = await httpLbs(req, manager)
        return print_(res.responseBody)

With credentials that are already known, newCredential(token, secret) and
signOAuth are all that's needed. RSA signatures aren't supported.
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

from prelude.base.classes import bind  #29 (line in Coconut source)
from prelude.base.classes import fmap  #29 (line in Coconut source)
from prelude.base.deriving import Bounded  #30 (line in Coconut source)
from prelude.base.deriving import deriving  #30 (line in Coconut source)
from prelude.base.deriving import Enum  #30 (line in Coconut source)
from prelude.base.deriving import Ord  #30 (line in Coconut source)
from prelude.base.deriving import Read  #30 (line in Coconut source)
from prelude.base.do_notation import do  #31 (line in Coconut source)
from prelude.base.io import IO  #32 (line in Coconut source)
from prelude.base.io import asIO  #32 (line in Coconut source)
from prelude.base.types import Either  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.types import Unit  #33 (line in Coconut source)
from prelude.base.types import maybe  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.Control.Exception import throwIO  #34 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #35 (line in Coconut source)
from prelude.Crypto.Hash import SHA1  #36 (line in Coconut source)
from prelude.Crypto.Hash import SHA256  #36 (line in Coconut source)
from prelude.Crypto.Hash import SHA512  #36 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #36 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #37 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #38 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #39 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #40 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64  #41 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertToBase  #41 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #42 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import getPOSIXTime  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import brConsume  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrl  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import setRequestIgnoreStatus  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import urlEncodedBody  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import _replace_header  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyBS  #56 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import _simplify  #56 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #57 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #57 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #57 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #58 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import SimpleQuery  #59 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseSimpleQuery  #59 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderSimpleQuery  #59 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #59 (line in Coconut source)


# Applications:


@deriving(Read)  #70 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SignMethod'))  #71 (line in Coconut source)
class _coconut_union_SignMethod(_coconut.union_base):  #71 (line in Coconut source)
    """
    data SignMethod = PLAINTEXT | HMACSHA1 | HMACSHA256 | HMACSHA512
    -- PLAINTEXT sends the secrets themselves, so it needs https
    """  #75 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    if TYPE_CHECKING:  #71 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PLAINTEXT], _coconut.typing.Type[HMACSHA1], _coconut.typing.Type[HMACSHA256], _coconut.typing.Type[HMACSHA512]], ...]]'  #71 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SignMethod]]'  #71 (line in Coconut source)
    else:  #71 (line in Coconut source)
        _coconut_union_variants = ('PLAINTEXT', 'HMACSHA1', 'HMACSHA256', 'HMACSHA512')  #71 (line in Coconut source)
class PLAINTEXT(_coconut_union_SignMethod, _coconut.collections.namedtuple("PLAINTEXT", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class HMACSHA1(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA1", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class HMACSHA256(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA256", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class HMACSHA512(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA512", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)



if TYPE_CHECKING:  #71 (line in Coconut source)
    SignMethod: _coconut.typing.TypeAlias = PLAINTEXT | HMACSHA1 | HMACSHA256 | HMACSHA512  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    _coconut_union_SignMethod.__union_variants__ = (PLAINTEXT, HMACSHA1, HMACSHA256, HMACSHA512)  #71 (line in Coconut source)
    _coconut_union_SignMethod.__union__ = _coconut_union_SignMethod  #71 (line in Coconut source)
    SignMethod = _coconut_union_SignMethod  #71 (line in Coconut source)

@deriving(Ord, Enum, Bounded, Read)  #82 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OAuthVersion'))  #83 (line in Coconut source)
class _coconut_union_OAuthVersion(_coconut.union_base):  #83 (line in Coconut source)
    """
    data OAuthVersion = OAuth10 | OAuth10a
    -- OAuth10 has no oauth_verifier
    """  #87 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OAuth10], _coconut.typing.Type[OAuth10a]], ...]]'  #83 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OAuthVersion]]'  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        _coconut_union_variants = ('OAuth10', 'OAuth10a')  #83 (line in Coconut source)
class OAuth10(_coconut_union_OAuthVersion, _coconut.collections.namedtuple("OAuth10", ()), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ()  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

class OAuth10a(_coconut_union_OAuthVersion, _coconut.collections.namedtuple("OAuth10a", ()), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ()  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)



if TYPE_CHECKING:  #83 (line in Coconut source)
    OAuthVersion: _coconut.typing.TypeAlias = OAuth10 | OAuth10a  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    _coconut_union_OAuthVersion.__union_variants__ = (OAuth10, OAuth10a)  #83 (line in Coconut source)
    _coconut_union_OAuthVersion.__union__ = _coconut_union_OAuthVersion  #83 (line in Coconut source)
    OAuthVersion = _coconut_union_OAuthVersion  #83 (line in Coconut source)

class OAuth(_coconut.NamedTuple("OAuth", [("oauthServerName", 'str'), ("oauthRequestUri", 'str'), ("oauthAccessTokenUri", 'str'), ("oauthAuthorizeUri", 'str'), ("oauthSignatureMethod", 'SignMethod'), ("oauthConsumerKey", 'bytes'), ("oauthConsumerSecret", 'bytes'), ("oauthCallback", 'Maybe[bytes]'), ("oauthRealm", 'Maybe[bytes]'), ("oauthVersion", 'OAuthVersion')])):  #92 (line in Coconut source)
    """
    data OAuth = OAuth {oauthServerName :: String, oauthRequestUri :: String, ...}
    -- an application; make one from newOAuth
    """  #107 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('oauthServerName', 'oauthRequestUri', 'oauthAccessTokenUri', 'oauthAuthorizeUri', 'oauthSignatureMethod', 'oauthConsumerKey', 'oauthConsumerSecret', 'oauthCallback', 'oauthRealm', 'oauthVersion')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        oauthServerName: str  #92 (line in Coconut source)
        oauthRequestUri: str  #92 (line in Coconut source)
        oauthAccessTokenUri: str  #92 (line in Coconut source)
        oauthAuthorizeUri: str  #92 (line in Coconut source)
        oauthSignatureMethod: SignMethod  #92 (line in Coconut source)
        oauthConsumerKey: bytes  #92 (line in Coconut source)
        oauthConsumerSecret: bytes  #92 (line in Coconut source)
        oauthCallback: Maybe[bytes]  #92 (line in Coconut source)
        oauthRealm: Maybe[bytes]  #92 (line in Coconut source)
        oauthVersion: OAuthVersion  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oauthServerName, oauthRequestUri, oauthAccessTokenUri, oauthAuthorizeUri, oauthSignatureMethod, oauthConsumerKey, oauthConsumerSecret, oauthCallback, oauthRealm, oauthVersion,) = _coconut.data_field_getters(10)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    def __new__(cls,  #92 (line in Coconut source)
        oauthServerName: str="",  #93 (line in Coconut source)
        oauthRequestUri: str="",  #94 (line in Coconut source)
        oauthAccessTokenUri: str="",  #95 (line in Coconut source)
        oauthAuthorizeUri: str="",  #96 (line in Coconut source)
        oauthSignatureMethod: SignMethod=HMACSHA1(),  #97 (line in Coconut source)
        oauthConsumerKey: bytes=b"",  #98 (line in Coconut source)
        oauthConsumerSecret: bytes=b"",  #99 (line in Coconut source)
        oauthCallback: Maybe[bytes]=nothing,  #100 (line in Coconut source)
        oauthRealm: Maybe[bytes]=nothing,  #101 (line in Coconut source)
        oauthVersion: OAuthVersion=OAuth10a()):  #102 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (oauthServerName, oauthRequestUri, oauthAccessTokenUri, oauthAuthorizeUri, oauthSignatureMethod, oauthConsumerKey, oauthConsumerSecret, oauthCallback, oauthRealm, oauthVersion))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #92 (line in Coconut source)
        _field_defaults = {"oauthServerName": __new__.__defaults__[0], "oauthRequestUri": __new__.__defaults__[1], "oauthAccessTokenUri": __new__.__defaults__[2], "oauthAuthorizeUri": __new__.__defaults__[3], "oauthSignatureMethod": __new__.__defaults__[4], "oauthConsumerKey": __new__.__defaults__[5], "oauthConsumerSecret": __new__.__defaults__[6], "oauthCallback": __new__.__defaults__[7], "oauthRealm": __new__.__defaults__[8], "oauthVersion": __new__.__defaults__[9]}  #92 (line in Coconut source)
    __record_syntax__ = True  #108 (line in Coconut source)

    @staticmethod  #110 (line in Coconut source)
    def __def__() -> OAuth:  #111 (line in Coconut source)
        return newOAuth  #111 (line in Coconut source)


    #: newOAuth :: OAuth
    #: -- set at least oauthConsumerKey and oauthConsumerSecret, which come from
    #: --  the service

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oauthServerName', 'oauthRequestUri', 'oauthAccessTokenUri', 'oauthAuthorizeUri', 'oauthSignatureMethod', 'oauthConsumerKey', 'oauthConsumerSecret', 'oauthCallback', 'oauthRealm', 'oauthVersion'))  #111 (line in Coconut source)

newOAuth: OAuth = OAuth()  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


class OAuthException(Exception):  #120 (line in Coconut source)
    """
    newtype OAuthException = OAuthException String
    """  #123 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #125 (line in Coconut source)
        return ((_coconut.isinstance)(other, OAuthException) and self.args == other.args)  #126 (line in Coconut source)


    def __hash__(self) -> int:  #129 (line in Coconut source)
        return hash(self.args)  #129 (line in Coconut source)


    # Credentials:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #129 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #129 (line in Coconut source)

class Credential(_coconut.NamedTuple("Credential", [("unCredential", 'SimpleQuery')])):  #135 (line in Coconut source)
    """
    newtype Credential = Credential {unCredential :: [(ByteString, ByteString)]}
    -- a token and its secret, and other parameters
    """  #139 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('unCredential',)  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        unCredential: SimpleQuery  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unCredential,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    __record_syntax__ = True  #140 (line in Coconut source)


    #: emptyCredential :: Credential
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unCredential',))  #140 (line in Coconut source)

emptyCredential: Credential = Credential([])  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


def newCredential(token: bytes, secret: bytes) -> Credential:  #147 (line in Coconut source)
    """
    newCredential :: ByteString -> ByteString -> Credential
    """  #150 (line in Coconut source)
    return Credential([(b"oauth_token", token), (b"oauth_token_secret", secret)])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCredential)  #147 (line in Coconut source)


def insert(name: bytes, value: bytes, cred: Credential) -> Credential:  #154 (line in Coconut source)
    """
    insert :: ByteString -> ByteString -> Credential -> Credential
    """  #157 (line in Coconut source)
    return Credential([(name, value), *delete(name, cred).unCredential])  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #154 (line in Coconut source)


def inserts(params: SimpleQuery, cred: Credential) -> Credential:  #161 (line in Coconut source)
    """
    inserts :: [(ByteString, ByteString)] -> Credential -> Credential
    """  #164 (line in Coconut source)
    return reduce(lambda so_far, param: insert(*param, so_far), params[::-1], cred)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inserts)  #161 (line in Coconut source)


def delete(name: bytes, cred: Credential) -> Credential:  #168 (line in Coconut source)
    """
    delete :: ByteString -> Credential -> Credential
    """  #171 (line in Coconut source)
    return Credential([(key, value) for key, value in cred.unCredential if key != name])  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def injectVerifier(verifier: bytes, cred: Credential) -> Credential:  #175 (line in Coconut source)
    """
    injectVerifier :: ByteString -> Credential -> Credential
    -- with what the service gave the user, for getAccessToken
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(insert)(b"oauth_verifier", verifier, cred)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(injectVerifier)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _get(name: bytes, cred: Credential) -> bytes:  #183 (line in Coconut source)
    return _coconut_tail_call_of(dict(cred.unCredential[::-1]).get)(  #183 (line in Coconut source)
        name, b"")  #184 (line in Coconut source)


# Signing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #183 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def paramEncode(s: bytes) -> bytes:  #191 (line in Coconut source)
    """
    paramEncode :: ByteString -> ByteString
    -- percent-encodes everything but letters, digits, and -._~
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(urlEncode)(True, s)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paramEncode)  #191 (line in Coconut source)


def _is_form(headers: _coconut.typing.Sequence[Header]) -> bool:  #199 (line in Coconut source)
    return any(  #199 (line in Coconut source)
        (name == hContentType and value == b"application/x-www-form-urlencoded"  #200 (line in Coconut source)
        for name, value in headers))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_form)  #199 (line in Coconut source)


@do  #205 (line in Coconut source)
@_coconut_lazy_annotated  #206 (line in Coconut source)
async def _load_body(req: Request) -> IO[bytes]:  #206 (line in Coconut source)
    """The whole body, even if it's one that would be streamed."""  #207 (line in Coconut source)
    _coconut_case_match_to_0 = _simplify(req.requestBody)  #208 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #209 (line in Coconut source)
    if TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #209 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #209 (line in Coconut source)
        contents = _coconut.unmatched  #209 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #209 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #209 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[0]  #209 (line in Coconut source)
            _coconut_case_match_check_0 = True  #209 (line in Coconut source)
    if _coconut_case_match_check_0:  #209 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #209 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #209 (line in Coconut source)
        return IO.__pure__(contents)  #210 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #211 (line in Coconut source)
            _coconut_match_set_name_gives_popper = _coconut.unmatched  #211 (line in Coconut source)
            gives_popper = _coconut.unmatched  #211 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #211 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #211 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #211 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #211 (line in Coconut source)
                    _coconut_match_set_name_gives_popper = _coconut_match_temp_2[1]  #211 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #211 (line in Coconut source)
        if _coconut_case_match_check_0:  #211 (line in Coconut source)
            gives_popper = _coconut_match_set_name_gives_popper  #211 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #211 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, gives_popper))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #211 (line in Coconut source)
            return asIO(gives_popper(lambda popper: (fmap)(b"".join, brConsume(popper))))  #212 (line in Coconut source)


    #: what's in a credential that's never sent or signed
    if _coconut_case_match_check_0 is False:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #208 (line in Coconut source)
                _coconut.match_already_handled()  #208 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #208 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #208 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #208 (line in Coconut source)
                    _coconut.match_already_handled()  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #208 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #208 (line in Coconut source)
            else:  #208 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #208 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #208 (line in Coconut source)


_SECRET = frozenset({b"realm", b"oauth_token_secret"})  #216 (line in Coconut source)


def _public(params: SimpleQuery) -> SimpleQuery:  #219 (line in Coconut source)
    return [(name, value) for name, value in params if name not in _SECRET]  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public)  #219 (line in Coconut source)


def _base_string(cred: Credential, req: Request, body: bytes) -> bytes:  #224 (line in Coconut source)
    """What's signed: the method, the URL, and every parameter, in order."""  #225 (line in Coconut source)
    _coconut_where_scheme_0, _coconut_where_usual_port_0 = (b"https", 443) if req.secure else (b"http", 80)  #232 (line in Coconut source)
    _coconut_where_port_0 = b"" if req.port == _coconut_where_usual_port_0 else b":%d" % req.port  #233 (line in Coconut source)
    _coconut_where_url_0 = b"%b://%b%b%b" % (_coconut_where_scheme_0, req.host.lower(), _coconut_where_port_0, req.path)  #234 (line in Coconut source)
    _coconut_where_form_0 = parseSimpleQuery(body) if _is_form(req.requestHeaders) else []  #235 (line in Coconut source)
    _coconut_where_everything_0 = [  #236 (line in Coconut source)
        *parseSimpleQuery(req.queryString), *_coconut_where_form_0, *_public(cred.unCredential)]  #237 (line in Coconut source)
    _coconut_where_params_0 = sorted(  #239 (line in Coconut source)
        ((paramEncode(name), paramEncode(value)) for name, value in _coconut_where_everything_0))  #240 (line in Coconut source)


    return b"&".join(  #226 (line in Coconut source)
        map(  #227 (line in Coconut source)
            paramEncode,  #228 (line in Coconut source)
            (req.method.upper(), _coconut_where_url_0, b"&".join((b"%b=%b" % param for param in _coconut_where_params_0)))))  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base_string)  #224 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    def _algorithm(how: SignMethod) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Optional[HashAlgorithm]]):  #244 (line in Coconut source)
        """The name of a way to sign, and the hash that it uses."""  #244 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #244 (line in Coconut source)
            if _coconut.isinstance(how, PLAINTEXT) or _coconut.isinstance(how, HMACSHA1) or _coconut.isinstance(how, HMACSHA256) or _coconut.isinstance(how, HMACSHA512):  #244 (line in Coconut source)
                pass  #244 (line in Coconut source)
            else:  #244 (line in Coconut source)
                _coconut.match_must_be_total(how)  #244 (line in Coconut source)
        if _coconut.isinstance(how, PLAINTEXT):  #247 (line in Coconut source)
            return (b"PLAINTEXT", None)  #247 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA1):  #248 (line in Coconut source)
            return (b"HMAC-SHA1", SHA1())  #248 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA256):  #249 (line in Coconut source)
            return (b"HMAC-SHA256", SHA256())  #249 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA512):  #250 (line in Coconut source)
            return (b"HMAC-SHA512", SHA512())  #250 (line in Coconut source)


        raise _coconut.NotImplementedError  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_match_params('1 how', {"how": 'SignMethod', "return": '(_coconut.typing.Tuple[bytes, _coconut.typing.Optional[HashAlgorithm]])'})  #244 (line in Coconut source)
    def _algorithm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """The name of a way to sign, and the hash that it uses."""  #244 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        if not _coconut_match_check_0:  #247 (line in Coconut source)
            if _coconut_match_args_len == 1:  #247 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PLAINTEXT):  #247 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, PLAINTEXT, 'PLAINTEXT', 0)  #247 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_0 = True  #247 (line in Coconut source)
            if _coconut_match_check_0:  #247 (line in Coconut source)

                return (b"PLAINTEXT", None)  #247 (line in Coconut source)

        if not _coconut_match_check_0:  #248 (line in Coconut source)
            if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, HMACSHA1):  #248 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, HMACSHA1, 'HMACSHA1', 0)  #248 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_0 = True  #248 (line in Coconut source)
            if _coconut_match_check_0:  #248 (line in Coconut source)

                return (b"HMAC-SHA1", SHA1())  #248 (line in Coconut source)

        if not _coconut_match_check_0:  #249 (line in Coconut source)
            if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, HMACSHA256):  #249 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, HMACSHA256, 'HMACSHA256', 0)  #249 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_match_check_0:  #249 (line in Coconut source)

                return (b"HMAC-SHA256", SHA256())  #249 (line in Coconut source)

        if not _coconut_match_check_0:  #250 (line in Coconut source)
            if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, HMACSHA512):  #250 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, HMACSHA512, 'HMACSHA512', 0)  #250 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_0 = True  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)

                return (b"HMAC-SHA512", SHA512())  #250 (line in Coconut source)



        if _coconut_match_check_0 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _algorithm', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)




@_coconut_tco  #253 (line in Coconut source)
def genSign(app: OAuth, cred: Credential, req: Request) -> IO[bytes]:  #253 (line in Coconut source)
    """
    genSign :: MonadIO m => OAuth -> Credential -> Request -> m ByteString
    -- the signature of a request
    """  #257 (line in Coconut source)
    _coconut_where_key_0 = b"&".join(  #261 (line in Coconut source)
        map(  #262 (line in Coconut source)
            paramEncode, (app.oauthConsumerSecret, _get(b"oauth_token_secret", cred))))  #263 (line in Coconut source)
    _coconut_where__name_0, _coconut_where_hashed_0 = _algorithm(app.oauthSignatureMethod)  #266 (line in Coconut source)


    if _coconut_where_hashed_0 is None:  #258 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(_coconut_where_key_0)  #258 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #258 (line in Coconut source)
        lambda body: convertToBase(Base64(), hmac(_coconut_where_hashed_0, _coconut_where_key_0, _base_string(cred, req, body))),  #259 (line in Coconut source)
        _load_body(req))  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genSign)  #253 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _with_app(app: OAuth, cred: Credential) -> Credential:  #269 (line in Coconut source)
    return _coconut_tail_call_of(inserts)([  #269 (line in Coconut source)
        (b"oauth_signature_method", _algorithm(app.oauthSignatureMethod)[0]),  #270 (line in Coconut source)
        (b"oauth_consumer_key", app.oauthConsumerKey),  #271 (line in Coconut source)
        (b"oauth_version", b"1.0")],  #272 (line in Coconut source)
        cred)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_app)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _body_hash(req: Request) -> IO[bytes]:  #276 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda body: convertToBase(Base64(), hashWith(SHA1(), body)), _load_body(req))  #277 (line in Coconut source)


#: how to put a signed credential in a request, given what goes before it in
#:  the header
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_hash)  #276 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    _AddAuth = _coconut.TypeAliasType("_AddAuth", '_coconut.typing.Callable[[bytes, Credential, Request], Request]')  # type: _coconut.typing.TypeAlias  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    _AddAuth = _coconut_type_alias('_AddAuth', '_coconut.typing.Callable[[bytes, Credential, Request], Request]', _coconut.globals())  #282 (line in Coconut source)



@_coconut_tco  #285 (line in Coconut source)
def _add_auth_header(  #285 (line in Coconut source)
    prefix: bytes,  #286 (line in Coconut source)
    cred: Credential,  #287 (line in Coconut source)
    req: Request  #288 (line in Coconut source)
    ) -> Request:  #289 (line in Coconut source)
    return _coconut_tail_call_of(_replace_header)(  #289 (line in Coconut source)
        hAuthorization,  #290 (line in Coconut source)
        prefix + b",".join(  #291 (line in Coconut source)
            (b'%b="%b"' % (paramEncode(k), paramEncode(v))  #292 (line in Coconut source)
            for k, v in _public(cred.unCredential))),  #293 (line in Coconut source)
        req)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_auth_header)  #285 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def addAuthBody(_: T.Any, cred: Credential, req: Request) -> Request:  #299 (line in Coconut source)
    """
    addAuthBody :: a -> Credential -> Request -> Request
    -- puts the credential in a form, rather than in a header, for
    --  accessTokenAddAuth
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodedBody)(_public(cred.unCredential), req)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAuthBody)  #299 (line in Coconut source)


@do  #308 (line in Coconut source)
@_coconut_lazy_annotated  #309 (line in Coconut source)
async def _sign(  #309 (line in Coconut source)
    app: OAuth,  #310 (line in Coconut source)
    cred: Credential,  #311 (line in Coconut source)
    with_hash: bool,  #312 (line in Coconut source)
    add_auth: _AddAuth,  #313 (line in Coconut source)
    req: Request  #314 (line in Coconut source)
    ) -> IO[Request]:  #315 (line in Coconut source)
    nonce = await getRandomBytes(16)  #316 (line in Coconut source)
    seconds = await getPOSIXTime  #317 (line in Coconut source)
    # (https://oauth.googlecode.com/svn/spec/ext/body_hash/1.0/oauth-bodyhash.html, for bodies that aren't forms)
    hashes: SimpleQuery = (  #319 (line in Coconut source)
        [(b"oauth_body_hash", await _body_hash(req)),]  #320 (line in Coconut source)
        if with_hash and not _is_form(req.requestHeaders)  #321 (line in Coconut source)
        else [])  #322 (line in Coconut source)
    token = inserts([  #324 (line in Coconut source)
        *hashes,  #325 (line in Coconut source)
        (b"oauth_nonce", nonce.hex().encode()),  #326 (line in Coconut source)
        (b"oauth_timestamp", b"%d" % int(nominalDiffTimeToSeconds(seconds)))],  #327 (line in Coconut source)
        _with_app(app, cred))  #328 (line in Coconut source)
    signature = await genSign(app, token, req)  #329 (line in Coconut source)
    prefix = maybe(b"OAuth ", (_coconut_left_section(_coconut.operator.mod, b'OAuth realm="%b",')), app.oauthRealm)  #330 (line in Coconut source)
    return IO.__pure__(  #331 (line in Coconut source)
        add_auth(prefix, insert(b"oauth_signature", signature, token), req))  #332 (line in Coconut source)



@_coconut_tco  #336 (line in Coconut source)
def signOAuth(app: OAuth, cred: Credential, req: Request) -> IO[Request]:  #336 (line in Coconut source)
    """
    signOAuth :: MonadIO m => OAuth -> Credential -> Request -> m Request
    -- the request, with a header that shows it comes from the application,
    --  on behalf of the user whose credential it is
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_sign)(app, cred, True, _add_auth_header, req)  #342 (line in Coconut source)


# Checking signatures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signOAuth)  #336 (line in Coconut source)


def _parse_auth(header: bytes) -> SimpleQuery:  #348 (line in Coconut source)
    """The parameters of a header, decoded."""  #349 (line in Coconut source)
    return [(  #350 (line in Coconut source)
            name.strip(),  #352 (line in Coconut source)
            parseSimpleQuery(b"x=" + value.strip().strip(b'"').replace(b"+", b"%2B"))[0][  #353 (line in Coconut source)
                1])  #354 (line in Coconut source)
        for name,  #357 (line in Coconut source)
        _eq,  #358 (line in Coconut source)
        value in (  #359 (line in Coconut source)
            part.partition(b"=")  #360 (line in Coconut source)
            for part in header[len(b"OAuth "):].split(b",")  #361 (line in Coconut source)
            if part.strip())]  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_auth)  #348 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _checked(ok: bool, what: str) -> ExceptT[OAuthException, IO, Unit]:  #367 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(IO.__pure__(Right(()) if ok else Left(OAuthException(what))))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #367 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def checkOAuth(  #371 (line in Coconut source)
    app: OAuth,  #372 (line in Coconut source)
    cred: Credential,  #373 (line in Coconut source)
    req: Request  #374 (line in Coconut source)
    ) -> ExceptT[OAuthException, IO, Request]:  #375 (line in Coconut source)
    """
    checkOAuth :: MonadIO m => OAuth -> Credential -> Request -> ExceptT OAuthException m Request
    -- whether a request was signed with the application's secret and the
    --  credential's, in its header or its form. (It's still up to the server
    --  to check that the oauth_timestamp is recent, and the oauth_nonce new.)
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(_check(app, cred, req))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkOAuth)  #371 (line in Coconut source)


@do  #385 (line in Coconut source)
@_coconut_lazy_annotated  #386 (line in Coconut source)
async def _check(  #386 (line in Coconut source)
    app: OAuth,  #387 (line in Coconut source)
    cred: Credential,  #388 (line in Coconut source)
    req: Request  #389 (line in Coconut source)
    ) -> IO[Either[OAuthException, Request]]:  #390 (line in Coconut source)
    body = await _load_body(req)  #391 (line in Coconut source)
    headers = [  #392 (line in Coconut source)
        value  #393 (line in Coconut source)
        for name, value in req.requestHeaders  #394 (line in Coconut source)
        if name == hAuthorization and value.startswith(b"OAuth ")]  #395 (line in Coconut source)
    form = parseSimpleQuery(body) if _is_form(req.requestHeaders) else []  #397 (line in Coconut source)
    sent = dict(_parse_auth(headers[0]) if headers else form)  #398 (line in Coconut source)
    # (what's in a form is signed as part of that)
    ours = {name for name, _value in cred.unCredential}  #400 (line in Coconut source)
    params = ([  #401 (line in Coconut source)
            (k, v)  #403 (line in Coconut source)
            for k, v in sent.items()  #404 (line in Coconut source)
            if k not in {b"realm", b"oauth_signature", *ours}]  #405 (line in Coconut source)
        if headers  #407 (line in Coconut source)
        else [])  #408 (line in Coconut source)
    unsigned = renderSimpleQuery(  #410 (line in Coconut source)
        False, [(k, v) for k, v in form if k != b"oauth_signature"])  #411 (line in Coconut source)
    # (a credential's token can be in both a form and the credential, but it was only signed once)
    known = _with_app(app, inserts(params, cred)) if headers else Credential([  #414 (line in Coconut source)
        (b"oauth_token_secret", _get(b"oauth_token_secret", cred)),])  #415 (line in Coconut source)
    signature = await genSign(  #417 (line in Coconut source)
        app, known, req if headers else req._replace(requestBody=RequestBodyBS(unsigned)))  #418 (line in Coconut source)
    actual_hash = await _body_hash(req)  #420 (line in Coconut source)
    result: Either[OAuthException, Request] = (  #421 (line in Coconut source)
        Left(OAuthException("oauth_signature parameter not found"))  #422 (line in Coconut source)
        if b"oauth_signature" not in sent  #423 (line in Coconut source)
        else Left(OAuthException("Failed test of oauth_body_hash"))  #424 (line in Coconut source)
        if not constEq(sent.get(b"oauth_body_hash", actual_hash), actual_hash)  #425 (line in Coconut source)
        else Left(OAuthException("Failed test of oauth_signature"))  #426 (line in Coconut source)
        if not constEq(sent[b"oauth_signature"], signature)  #427 (line in Coconut source)
        else Right(req))  #428 (line in Coconut source)
    return IO.__pure__(result)  #430 (line in Coconut source)


# Getting credentials:



@_coconut_tco  #436 (line in Coconut source)
def addScope(scope: bytes, req: Request) -> Request:  #436 (line in Coconut source)
    """
    addScope :: ByteString -> Request -> Request
    """  #439 (line in Coconut source)
    if scope:  #440 (line in Coconut source)
        return _coconut_tail_call_of(urlEncodedBody)([(b"scope", scope),], req)  #440 (line in Coconut source)
    return req  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addScope)  #436 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def addMaybeProxy(proxy: Maybe[Proxy], req: Request) -> Request:  #443 (line in Coconut source)
    """
    addMaybeProxy :: Maybe Proxy -> Request -> Request
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=proxy)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMaybeProxy)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def _credential_from(res: Response[bytes]) -> Either[Response[bytes], Credential]:  #450 (line in Coconut source)
    if res.responseStatus == status200:  #452 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Credential(parseSimpleQuery(res.responseBody)))  #451 (line in Coconut source)
    return _coconut_tail_call_of(Left)(res)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_credential_from)  #450 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def _or_throw(what: str, result: Either[Response[bytes], Credential]) -> IO[Credential]:  #457 (line in Coconut source)
    _coconut_case_match_to_1 = result  #458 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #459 (line in Coconut source)
    if TYPE_CHECKING:  #459 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #459 (line in Coconut source)
        _coconut_match_set_name_cred = _coconut.unmatched  #459 (line in Coconut source)
        cred = _coconut.unmatched  #459 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #459 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #459 (line in Coconut source)
            _coconut_match_set_name_cred = _coconut_match_temp_11[0]  #459 (line in Coconut source)
            _coconut_case_match_check_1 = True  #459 (line in Coconut source)
    if _coconut_case_match_check_1:  #459 (line in Coconut source)
        cred = _coconut_match_set_name_cred  #459 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #459 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(cred)  #459 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #460 (line in Coconut source)
        if TYPE_CHECKING:  #460 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #460 (line in Coconut source)
            _coconut_match_set_name_res = _coconut.unmatched  #460 (line in Coconut source)
            res = _coconut.unmatched  #460 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #460 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #460 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #460 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_12[0]  #460 (line in Coconut source)
                _coconut_case_match_check_1 = True  #460 (line in Coconut source)
        if _coconut_case_match_check_1:  #460 (line in Coconut source)
            res = _coconut_match_set_name_res  #460 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #460 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(  #460 (line in Coconut source)
                OAuthException(  #461 (line in Coconut source)
                    f"{what} Failed: {res.responseBody.decode('utf-8', 'replace')}"))  #462 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #458 (line in Coconut source)
        if TYPE_CHECKING:  #458 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #458 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #458 (line in Coconut source)
                _coconut.match_already_handled()  #458 (line in Coconut source)
            else:  #458 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #458 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #458 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_1)  #458 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_throw)  #457 (line in Coconut source)


@do  #467 (line in Coconut source)
@_coconut_lazy_annotated  #468 (line in Coconut source)
async def _post(  #468 (line in Coconut source)
    url: str,  #469 (line in Coconut source)
    hook: _coconut.typing.Callable[[Request], Request],  #470 (line in Coconut source)
    sign: _coconut.typing.Callable[[Request], IO[Request]],  #471 (line in Coconut source)
    manager: Manager  #472 (line in Coconut source)
    ) -> IO[T.Any]:  #473 (line in Coconut source)
    req = await asIO(parseUrl(url))  #474 (line in Coconut source)
    signed = await sign(hook(setRequestIgnoreStatus(req)._replace(method=b"POST")))  #475 (line in Coconut source)
    return (fmap)(_credential_from, httpLbs(signed, manager))  #476 (line in Coconut source)



@_coconut_tco  #479 (line in Coconut source)
def getTemporaryCredential_(  #479 (line in Coconut source)
    hook: _coconut.typing.Callable[[Request], Request],  #480 (line in Coconut source)
    app: OAuth,  #481 (line in Coconut source)
    manager: Manager  #482 (line in Coconut source)
    ) -> IO[Credential]:  #483 (line in Coconut source)
    """
    getTemporaryCredential' :: MonadIO m => (Request -> Request) -> OAuth -> Manager -> m Credential
    -- given what else to do to the request
    """  #487 (line in Coconut source)
    _coconut_where_cred_0 = maybe(  #491 (line in Coconut source)
        emptyCredential,  #492 (line in Coconut source)
        lambda callback: insert(b"oauth_callback", callback, emptyCredential),  #493 (line in Coconut source)
        app.oauthCallback)  #494 (line in Coconut source)

    @_coconut_tco  #497 (line in Coconut source)
    def _coconut_where_sign_0(req: Request) -> IO[Request]:  #497 (line in Coconut source)
        return _coconut_tail_call_of(_sign)(  #497 (line in Coconut source)
            app, _coconut_where_cred_0, False, _add_auth_header, req)  #498 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_sign_0, None, lambda: {"Request": lambda: Request, "IO": lambda: IO})  #497 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_post(app.oauthRequestUri, hook, _coconut_where_sign_0, manager), _coconut_partial(_or_throw,  #488 (line in Coconut source)
        "Gaining OAuth Temporary Credential"))  #489 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredential_)  #479 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def getTemporaryCredential(app: OAuth, manager: Manager) -> IO[Credential]:  #502 (line in Coconut source)
    """
    getTemporaryCredential :: MonadIO m => OAuth -> Manager -> m Credential
    -- what authorizeUrl needs
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(ident, app, manager)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredential)  #502 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def getTemporaryCredentialWithScope(  #510 (line in Coconut source)
    scope: bytes,  #511 (line in Coconut source)
    app: OAuth,  #512 (line in Coconut source)
    manager: Manager  #513 (line in Coconut source)
    ) -> IO[Credential]:  #514 (line in Coconut source)
    """
    getTemporaryCredentialWithScope :: MonadIO m => ByteString -> OAuth -> Manager -> m Credential
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(_coconut_partial(addScope, scope), app, manager)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredentialWithScope)  #510 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def getTemporaryCredentialProxy(  #521 (line in Coconut source)
    proxy: Maybe[Proxy],  #522 (line in Coconut source)
    app: OAuth,  #523 (line in Coconut source)
    manager: Manager  #524 (line in Coconut source)
    ) -> IO[Credential]:  #525 (line in Coconut source)
    """
    getTemporaryCredentialProxy :: MonadIO m => Maybe Proxy -> OAuth -> Manager -> m Credential
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(_coconut_partial(addMaybeProxy, proxy), app, manager)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredentialProxy)  #521 (line in Coconut source)


def authorizeUrl_(  #532 (line in Coconut source)
    params: _coconut.typing.Callable[[OAuth, Credential], SimpleQuery],  #533 (line in Coconut source)
    app: OAuth,  #534 (line in Coconut source)
    cred: Credential  #535 (line in Coconut source)
    ) -> str:  #536 (line in Coconut source)
    """
    authorizeUrl' :: (OAuth -> Credential -> SimpleQuery) -> OAuth -> Credential -> String
    -- with other parameters than the application's key
    """  #540 (line in Coconut source)
    _coconut_where_callback_0 = maybe([], lambda uri: [(b"oauth_callback", uri),], app.oauthCallback)  #545 (line in Coconut source)
    _coconut_where_token_0 = (b"oauth_token", _get(b"oauth_token", cred))  #546 (line in Coconut source)


    return (  #541 (line in Coconut source)
        app.oauthAuthorizeUri  #542 (line in Coconut source)
        + renderSimpleQuery(True, [*_coconut_where_callback_0, _coconut_where_token_0, *params(app, cred)]).decode())  #543 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(authorizeUrl_)  #532 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def authorizeUrl(app: OAuth, cred: Credential) -> str:  #549 (line in Coconut source)
    """
    authorizeUrl :: OAuth -> Credential -> String
    -- where the user goes to let the application in, given a temporary
    --  credential. The service then gives them a verifier.
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(authorizeUrl_)(  #555 (line in Coconut source)
        lambda app_, _cred: [(b"oauth_consumer_key", app_.oauthConsumerKey),], app, cred)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(authorizeUrl)  #549 (line in Coconut source)


class AccessTokenRequest(_coconut.NamedTuple("AccessTokenRequest", [("accessTokenAddAuth", '_AddAuth'), ("accessTokenRequestHook", '_coconut.typing.Callable[[Request], Request]'), ("accessTokenOAuth", 'OAuth'), ("accessTokenTemporaryCredential", 'Credential'), ("accessTokenManager", 'Manager')])):  #560 (line in Coconut source)
    """
    data AccessTokenRequest = AccessTokenRequest {accessTokenAddAuth :: ByteString -> Credential -> Request -> Request, ...}
    """  #569 (line in Coconut source)


    __slots__ = ()  #560 (line in Coconut source)
    _coconut_is_data = True  #560 (line in Coconut source)
    __match_args__ = ('accessTokenAddAuth', 'accessTokenRequestHook', 'accessTokenOAuth', 'accessTokenTemporaryCredential', 'accessTokenManager')  #560 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #560 (line in Coconut source)
    def __eq__(self, other):  #560 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #560 (line in Coconut source)
    def __hash__(self):  #560 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #560 (line in Coconut source)
    if not TYPE_CHECKING:  #560 (line in Coconut source)
        accessTokenAddAuth: _AddAuth  #560 (line in Coconut source)
        accessTokenRequestHook: _coconut.typing.Callable[[Request], Request]  #560 (line in Coconut source)
        accessTokenOAuth: OAuth  #560 (line in Coconut source)
        accessTokenTemporaryCredential: Credential  #560 (line in Coconut source)
        accessTokenManager: Manager  #560 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #560 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #560 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #560 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #560 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #560 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accessTokenAddAuth, accessTokenRequestHook, accessTokenOAuth, accessTokenTemporaryCredential, accessTokenManager,) = _coconut.data_field_getters(5)  #560 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #560 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accessTokenAddAuth', 'accessTokenRequestHook', 'accessTokenOAuth', 'accessTokenTemporaryCredential', 'accessTokenManager'))  #560 (line in Coconut source)

def defaultAccessTokenRequest(  #572 (line in Coconut source)
    app: OAuth,  #573 (line in Coconut source)
    cred: Credential,  #574 (line in Coconut source)
    manager: Manager  #575 (line in Coconut source)
    ) -> AccessTokenRequest:  #576 (line in Coconut source)
    """
    defaultAccessTokenRequest :: OAuth -> Credential -> Manager -> AccessTokenRequest
    """  #579 (line in Coconut source)
    return AccessTokenRequest(_add_auth_header, ident, app, cred, manager)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultAccessTokenRequest)  #572 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def getAccessTokenWith(  #583 (line in Coconut source)
    params: AccessTokenRequest  #584 (line in Coconut source)
    ) -> IO[Either[Response[bytes], Credential]]:  #585 (line in Coconut source)
    """
    getAccessTokenWith :: MonadIO m => AccessTokenRequest -> m (Either (Response ByteString) Credential)
    -- or the response, if it wasn't a success
    """  #589 (line in Coconut source)
    _coconut_where_app_0 = params.accessTokenOAuth  #596 (line in Coconut source)
    _coconut_where_given_0 = params.accessTokenTemporaryCredential  #597 (line in Coconut source)
    _coconut_where_cred_1 = (  #598 (line in Coconut source)
        delete(b"oauth_verifier", _coconut_where_given_0) if _coconut_where_app_0.oauthVersion == OAuth10() else _coconut_where_given_0)  #599 (line in Coconut source)

    @_coconut_tco  #602 (line in Coconut source)
    def _coconut_where_sign_1(req: Request) -> IO[Request]:  #602 (line in Coconut source)
        return _coconut_tail_call_of(_sign)(  #602 (line in Coconut source)
            _coconut_where_app_0, _coconut_where_cred_1, False, params.accessTokenAddAuth, req)  #603 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_sign_1, None, lambda: {"Request": lambda: Request, "IO": lambda: IO})  #602 (line in Coconut source)


    return _coconut_tail_call_of(_post)(  #590 (line in Coconut source)
        _coconut_where_app_0.oauthAccessTokenUri,  #591 (line in Coconut source)
        params.accessTokenRequestHook,  #592 (line in Coconut source)
        _coconut_where_sign_1,  #593 (line in Coconut source)
        params.accessTokenManager)  #594 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTokenWith)  #583 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def getAccessToken_(  #607 (line in Coconut source)
    hook: _coconut.typing.Callable[[Request], Request],  #608 (line in Coconut source)
    app: OAuth,  #609 (line in Coconut source)
    cred: Credential,  #610 (line in Coconut source)
    manager: Manager  #611 (line in Coconut source)
    ) -> IO[Credential]:  #612 (line in Coconut source)
    """
    getAccessToken' :: MonadIO m => (Request -> Request) -> OAuth -> Credential -> Manager -> m Credential
    """  #615 (line in Coconut source)
    _coconut_where_params_1 = defaultAccessTokenRequest(app, cred, manager)._replace(  #617 (line in Coconut source)
        accessTokenRequestHook=hook)  #618 (line in Coconut source)


    return _coconut_tail_call_of((bind))(getAccessTokenWith(_coconut_where_params_1), _coconut_partial(_or_throw, "Gaining OAuth Token Credential"))  #616 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessToken_)  #607 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def getAccessToken(app: OAuth, cred: Credential, manager: Manager) -> IO[Credential]:  #622 (line in Coconut source)
    """
    getAccessToken :: MonadIO m => OAuth -> Credential -> Manager -> m Credential
    -- the credential to sign requests with, given the temporary one with the
    --  user's verifier
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(getAccessToken_)(ident, app, cred, manager)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessToken)  #622 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def getAccessTokenProxy(  #631 (line in Coconut source)
    proxy: Maybe[Proxy],  #632 (line in Coconut source)
    app: OAuth,  #633 (line in Coconut source)
    cred: Credential,  #634 (line in Coconut source)
    manager: Manager  #635 (line in Coconut source)
    ) -> IO[Credential]:  #636 (line in Coconut source)
    """
    getAccessTokenProxy :: MonadIO m => Maybe Proxy -> OAuth -> Credential -> Manager -> m Credential
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(getAccessToken_)(_coconut_partial(addMaybeProxy, proxy), app, cred, manager)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTokenProxy)  #631 (line in Coconut source)


getTokenCredential = getAccessToken  #643 (line in Coconut source)
getTokenCredentialProxy = getAccessTokenProxy  #644 (line in Coconut source)


__all__ = [  #647 (line in Coconut source)
    "signOAuth",  #648 (line in Coconut source)
    "SignMethod",  #649 (line in Coconut source)
    "OAuthVersion",  #650 (line in Coconut source)
    "OAuth",  #651 (line in Coconut source)
    "newOAuth",  #652 (line in Coconut source)
    "OAuthException",  #653 (line in Coconut source)
    "Credential",  #654 (line in Coconut source)
    "emptyCredential",  #655 (line in Coconut source)
    "newCredential",  #656 (line in Coconut source)
    "insert",  #657 (line in Coconut source)
    "inserts",  #658 (line in Coconut source)
    "delete",  #659 (line in Coconut source)
    "injectVerifier",  #660 (line in Coconut source)
    "paramEncode",  #661 (line in Coconut source)
    "genSign",  #662 (line in Coconut source)
    "addAuthBody",  #663 (line in Coconut source)
    "checkOAuth",  #664 (line in Coconut source)
    "addScope",  #665 (line in Coconut source)
    "addMaybeProxy",  #666 (line in Coconut source)
    "getTemporaryCredential_",  #667 (line in Coconut source)
    "getTemporaryCredential",  #668 (line in Coconut source)
    "getTemporaryCredentialWithScope",  #669 (line in Coconut source)
    "getTemporaryCredentialProxy",  #670 (line in Coconut source)
    "authorizeUrl_",  #671 (line in Coconut source)
    "authorizeUrl",  #672 (line in Coconut source)
    "AccessTokenRequest",  #673 (line in Coconut source)
    "defaultAccessTokenRequest",  #674 (line in Coconut source)
    "getAccessTokenWith",  #675 (line in Coconut source)
    "getAccessToken_",  #676 (line in Coconut source)
    "getAccessToken",  #677 (line in Coconut source)
    "getAccessTokenProxy",  #678 (line in Coconut source)
    "getTokenCredential",  #679 (line in Coconut source)
    "getTokenCredentialProxy"]  #680 (line in Coconut source)
