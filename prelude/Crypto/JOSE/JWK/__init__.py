#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc6a47617

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Crypto/JOSE/JWK/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.JOSE.JWK (the jose package): keys as JSON (RFC 7517).

    key = await genJWK(ECGenParam(P_256()))
    encode(key)                    # with its secret part
    encode(asPublicKey(key).x)     # for everyone
    eitherDecode(JWK, text)

A secret that both sides know is fromOctets(b"…"), of at least 32 random bytes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.Crypto.Hash import Digest  #17 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #17 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #18 (line in Coconut source)
from prelude.Crypto.JOSE.Error import AlgorithmMismatch  #19 (line in Coconut source)
from prelude.Crypto.JOSE.Error import Error  #19 (line in Coconut source)
from prelude.Crypto.JOSE.Error import KeyMismatch  #19 (line in Coconut source)
from prelude.Crypto.JOSE.Error import KeySizeTooSmall  #19 (line in Coconut source)
import prelude.Crypto.JOSE.JWA.JWE as _JWE  #25 (line in Coconut source)
import prelude.Crypto.JOSE.JWA.JWK as _JWK  #26 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE.JWA.JWK")  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Crypto.JOSE.JWA.JWK import *  # NOQA (re-exported)  #27 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #27 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE.JWA.JWS")  # NOQA (every algorithm is looked for)  #28 (line in Coconut source)
from prelude.Crypto.JOSE.JWA.JWS import *  # NOQA (every algorithm is looked for)  #28 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every algorithm is looked for)  #28 (line in Coconut source)
from prelude.Crypto.JOSE.Types import base64url  #29 (line in Coconut source)
from prelude.Crypto.JOSE.Types import certificates  #29 (line in Coconut source)
from prelude.Crypto.JOSE.Types import certificateText  #29 (line in Coconut source)
from prelude.Crypto.JOSE.Types import octets  #29 (line in Coconut source)
import prelude.Crypto.PubKey.Curve448 as _Curve448  #30 (line in Coconut source)
import prelude.Crypto.PubKey.Curve25519 as _Curve25519  #31 (line in Coconut source)
import prelude.Crypto.PubKey.Ed448 as _Ed448  #32 (line in Coconut source)
import prelude.Crypto.PubKey.Ed25519 as _Ed25519  #33 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PrivateKey  #34 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PublicKey  #34 (line in Coconut source)
import prelude.Data.Aeson as _A  #35 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #36 (line in Coconut source)
from prelude.Data.ByteArray import convert  #36 (line in Coconut source)
from prelude.Data.ByteArray import ScrubbedBytes  #36 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Data.X509")  # NOQA (every kind of key is converted)  #37 (line in Coconut source)
from prelude.Data.X509 import *  # NOQA (every kind of key is converted)  #37 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (every kind of key is converted)  #37 (line in Coconut source)


class _coconut_union_JWKAlg(_coconut.union_base):  #40 (line in Coconut source)
    """
    data JWKAlg = JWSAlg Alg | JWEAlg Alg
    """  #43 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JWSAlg], _coconut.typing.Type[JWEAlg]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JWKAlg]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('JWSAlg', 'JWEAlg')  #40 (line in Coconut source)

    def __toJSON__(self: JWKAlg) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
        return T.cast(T.Any, self[0]).__toJSON__()  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, JWKAlg]:  #51 (line in Coconut source)
        _coconut_where_signing_0 = _A.parseJSON(Alg, v)  #56 (line in Coconut source)


        if (isinstance)(_coconut_where_signing_0, Right):  #53 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_signing_0.__fmap__)(JWSAlg)  #52 (line in Coconut source)
        return _coconut_tail_call_of(_A.parseJSON(_JWE.Alg, v).__fmap__)(JWEAlg)  #54 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_JWKAlg = _coconut.class_named(_coconut_py_str('JWKAlg'))(_coconut_union_JWKAlg)  #40 (line in Coconut source)
class JWSAlg(_coconut_union_JWKAlg, _coconut.NamedTuple("JWSAlg", [("jws", 'Alg')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('jws',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        jws: Alg  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jws,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jws',))  #44 (line in Coconut source)
class JWEAlg(_coconut_union_JWKAlg, _coconut.NamedTuple("JWEAlg", [("jwe", '_JWE.Alg')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('jwe',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        jwe: _JWE.Alg  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jwe,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jwe',))  #45 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    JWKAlg: _coconut.typing.TypeAlias = JWSAlg | JWEAlg  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_JWKAlg.__union_variants__ = (JWSAlg, JWEAlg)  #40 (line in Coconut source)
    _coconut_union_JWKAlg.__union__ = _coconut_union_JWKAlg  #40 (line in Coconut source)
    JWKAlg = _coconut_union_JWKAlg  #40 (line in Coconut source)

class _coconut_union_KeyUse(_coconut.union_base):  #59 (line in Coconut source)
    """data KeyUse = Sig | Enc"""  #60 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Sig], _coconut.typing.Type[Enc]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KeyUse]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('Sig', 'Enc')  #59 (line in Coconut source)

    @_coconut_tco  #65 (line in Coconut source)
    def __toJSON__(self: KeyUse) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)
        return _coconut_tail_call_of(_A.String)(type(self).__name__.lower())  #65 (line in Coconut source)


    if TYPE_CHECKING:  #67 (line in Coconut source)
        @staticmethod  #67 (line in Coconut source)
        @_coconut_tco  #67 (line in Coconut source)
        def __parseJSON__(v: _A.Value) -> Either[str, KeyUse]:  #67 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
            if _coconut.isinstance(v, _A.String) and _coconut.bool():  #70 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(v))[0]  #70 (line in Coconut source)
                assert _coconut_case_item_0 == "sig"  #70 (line in Coconut source)
                return Right(Sig())  #70 (line in Coconut source)
            if _coconut.isinstance(v, _A.String) and _coconut.bool():  #71 (line in Coconut source)
                _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(v))[0]  #71 (line in Coconut source)
                assert _coconut_case_item_1 == "enc"  #71 (line in Coconut source)
                return Right(Enc())  #71 (line in Coconut source)
            return Left("unrecognised value")  #72 (line in Coconut source)


    else:  #67 (line in Coconut source)
        @staticmethod  #67 (line in Coconut source)
        @_coconut_tco  #68 (line in Coconut source)
        @_coconut_match_params('1 v', {"v": '_A.Value', "return": 'Either[str, KeyUse]'}, classdict=_coconut.locals())  #68 (line in Coconut source)
        def __parseJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #68 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #68 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
            if not TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #68 (line in Coconut source)
            if not _coconut_match_check_0:  #70 (line in Coconut source)
                if not TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut_isinstance(_coconut_match_args[0], _A.String)) if _coconut_match_args_len == 1 else False  #70 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #70 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #70 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_1, _A.String)):  #70 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                            if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == "sig"):  #70 (line in Coconut source)
                                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                    _coconut_match_check_0 = True  #70 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #70 (line in Coconut source)
                                _coconut_match_check_0 = None  #70 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_1, _A.String, '_A.String', 1, ())  #70 (line in Coconut source)
                    if _coconut_match_check_0:  #70 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(Sig())  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #71 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #71 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_2, _A.String)):  #71 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, _A.String, '_A.String', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_2 else _coconut_match_temp_2  # type: _coconut_matched_fields  #71 (line in Coconut source)
                            if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "enc"):  #71 (line in Coconut source)
                                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                    _coconut_match_check_0 = True  #71 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #71 (line in Coconut source)
                                _coconut_match_check_0 = None  #71 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, _A.String, '_A.String', 1, ())  #71 (line in Coconut source)
                    if _coconut_match_check_0:  #71 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(Enc())  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("unrecognised value")  #72 (line in Coconut source)



            if not _coconut_match_check_0:  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __parseJSON__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #68 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_KeyUse = _coconut.class_named(_coconut_py_str('KeyUse'))(_coconut_union_KeyUse)  #59 (line in Coconut source)
class Sig(_coconut_union_KeyUse, _coconut.collections.namedtuple("Sig", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class Enc(_coconut_union_KeyUse, _coconut.collections.namedtuple("Enc", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    KeyUse: _coconut.typing.TypeAlias = Sig | Enc  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_KeyUse.__union_variants__ = (Sig, Enc)  #59 (line in Coconut source)
    _coconut_union_KeyUse.__union__ = _coconut_union_KeyUse  #59 (line in Coconut source)
    KeyUse = _coconut_union_KeyUse  #59 (line in Coconut source)

_KEY_OPS = {  #75 (line in Coconut source)
    "sign": _coconut_implicit_lambda(lambda _=None: Sign()), "verify": _coconut_implicit_lambda(lambda _=None: Verify()), "encrypt": _coconut_implicit_lambda(lambda _=None: Encrypt()),  #76 (line in Coconut source)
    "decrypt": _coconut_implicit_lambda(lambda _=None: Decrypt()), "wrapKey": _coconut_implicit_lambda(lambda _=None: WrapKey()), "unwrapKey": _coconut_implicit_lambda(lambda _=None: UnwrapKey()),  #77 (line in Coconut source)
    "deriveKey": _coconut_implicit_lambda(lambda _=None: DeriveKey()), "deriveBits": _coconut_implicit_lambda(lambda _=None: DeriveBits())}  #78 (line in Coconut source)


class _coconut_union_KeyOp(_coconut.union_base):  #82 (line in Coconut source)
    """
    data KeyOp = Sign | Verify | Encrypt | Decrypt | WrapKey | UnwrapKey | DeriveKey | DeriveBits
    """  #85 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Sign], _coconut.typing.Type[Verify], _coconut.typing.Type[Encrypt], _coconut.typing.Type[Decrypt], _coconut.typing.Type[WrapKey], _coconut.typing.Type[UnwrapKey], _coconut.typing.Type[DeriveKey], _coconut.typing.Type[DeriveBits]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KeyOp]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('Sign', 'Verify', 'Encrypt', 'Decrypt', 'WrapKey', 'UnwrapKey', 'DeriveKey', 'DeriveBits')  #82 (line in Coconut source)

    @_coconut_tco  #96 (line in Coconut source)
    def __toJSON__(self: KeyOp) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
        _coconut_where_name_0 = type(self).__name__  #97 (line in Coconut source)

        return _coconut_tail_call_of(_A.String)(_coconut_where_name_0[0].lower() + _coconut_where_name_0[1:])  #96 (line in Coconut source)


    if TYPE_CHECKING:  #99 (line in Coconut source)
        @staticmethod  #99 (line in Coconut source)
        @_coconut_tco  #99 (line in Coconut source)
        def __parseJSON__(v: _A.Value) -> Either[str, KeyOp]:  #99 (line in Coconut source)

            _coconut_case_fields_2 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
            if _coconut.isinstance(v, _A.String):  #102 (line in Coconut source)
                name = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(v))[0]  #102 (line in Coconut source)
                if name in _KEY_OPS:  #102 (line in Coconut source)
                    return Right(_KEY_OPS[name]())  #102 (line in Coconut source)
            return Left("unrecognised value")  #103 (line in Coconut source)


    else:  #99 (line in Coconut source)
        @staticmethod  #99 (line in Coconut source)
        @_coconut_tco  #100 (line in Coconut source)
        @_coconut_match_params('1 v', {"v": '_A.Value', "return": 'Either[str, KeyOp]'}, classdict=_coconut.locals())  #100 (line in Coconut source)
        def __parseJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #100 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #100 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            if not _coconut_match_check_1:  #102 (line in Coconut source)
                if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #102 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_4, _A.String):  #102 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #102 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_1 = True  #102 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #102 (line in Coconut source)
                            _coconut_match_check_1 = None  #102 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_4, _A.String, '_A.String', 1, ())  #102 (line in Coconut source)
                if _coconut_match_check_1:  #102 (line in Coconut source)
                    name = _coconut_match_set_name_name  #102 (line in Coconut source)
                    if name in _KEY_OPS:  #102 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(_KEY_OPS[name]())  #102 (line in Coconut source)
                    else:  #102 (line in Coconut source)
                        _coconut_match_check_1 = False  #102 (line in Coconut source)

            if not _coconut_match_check_1:  #103 (line in Coconut source)
                if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("unrecognised value")  #103 (line in Coconut source)



            if not _coconut_match_check_1:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __parseJSON__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #100 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #82 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_KeyOp = _coconut.class_named(_coconut_py_str('KeyOp'))(_coconut_union_KeyOp)  #82 (line in Coconut source)
class Sign(_coconut_union_KeyOp, _coconut.collections.namedtuple("Sign", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class Verify(_coconut_union_KeyOp, _coconut.collections.namedtuple("Verify", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

class Encrypt(_coconut_union_KeyOp, _coconut.collections.namedtuple("Encrypt", ()), _coconut.union_variant):  #88 (line in Coconut source)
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

class Decrypt(_coconut_union_KeyOp, _coconut.collections.namedtuple("Decrypt", ()), _coconut.union_variant):  #89 (line in Coconut source)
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

class WrapKey(_coconut_union_KeyOp, _coconut.collections.namedtuple("WrapKey", ()), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ()  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)

class UnwrapKey(_coconut_union_KeyOp, _coconut.collections.namedtuple("UnwrapKey", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class DeriveKey(_coconut_union_KeyOp, _coconut.collections.namedtuple("DeriveKey", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class DeriveBits(_coconut_union_KeyOp, _coconut.collections.namedtuple("DeriveBits", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    KeyOp: _coconut.typing.TypeAlias = Sign | Verify | Encrypt | Decrypt | WrapKey | UnwrapKey | DeriveKey | DeriveBits  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_KeyOp.__union_variants__ = (Sign, Verify, Encrypt, Decrypt, WrapKey, UnwrapKey, DeriveKey, DeriveBits)  #82 (line in Coconut source)
    _coconut_union_KeyOp.__union__ = _coconut_union_KeyOp  #82 (line in Coconut source)
    KeyOp = _coconut_union_KeyOp  #82 (line in Coconut source)

class JWK(_coconut.NamedTuple("JWK", [("jwkMaterial", 'KeyMaterial'), ("jwkUse", 'Maybe[KeyUse]'), ("jwkKeyOps", 'Maybe[_coconut.typing.Sequence[KeyOp]]'), ("jwkAlg", 'Maybe[JWKAlg]'), ("jwkKid", 'Maybe[str]'), ("jwkX5u", 'Maybe[str]'), ("jwkX5c", 'Maybe[_coconut.typing.Sequence[SignedCertificate]]'), ("jwkX5t", 'Maybe[bytes]'), ("jwkX5tS256", 'Maybe[bytes]')])):  #106 (line in Coconut source)
    """
    data JWK = JWK {
        jwkMaterial :: KeyMaterial
      , jwkUse :: Maybe KeyUse, jwkKeyOps :: Maybe [KeyOp], jwkAlg :: Maybe JWKAlg   -- what it's for
      , jwkKid :: Maybe Text                                   -- which key it is
      , jwkX5u :: Maybe URI, jwkX5c :: Maybe (NonEmpty SignedCertificate)
      , jwkX5t :: Maybe Base64SHA1, jwkX5tS256 :: Maybe Base64SHA256   -- its certificate
    }
    -- change one with key._replace(jwkKid=Just("2027-01")), or setJWKX5c
    """  #126 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('jwkMaterial', 'jwkUse', 'jwkKeyOps', 'jwkAlg', 'jwkKid', 'jwkX5u', 'jwkX5c', 'jwkX5t', 'jwkX5tS256')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        jwkMaterial: KeyMaterial  #106 (line in Coconut source)
        jwkUse: Maybe[KeyUse]  #106 (line in Coconut source)
        jwkKeyOps: Maybe[_coconut.typing.Sequence[KeyOp]]  #106 (line in Coconut source)
        jwkAlg: Maybe[JWKAlg]  #106 (line in Coconut source)
        jwkKid: Maybe[str]  #106 (line in Coconut source)
        jwkX5u: Maybe[str]  #106 (line in Coconut source)
        jwkX5c: Maybe[_coconut.typing.Sequence[SignedCertificate]]  #106 (line in Coconut source)
        jwkX5t: Maybe[bytes]  #106 (line in Coconut source)
        jwkX5tS256: Maybe[bytes]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jwkMaterial, jwkUse, jwkKeyOps, jwkAlg, jwkKid, jwkX5u, jwkX5c, jwkX5t, jwkX5tS256,) = _coconut.data_field_getters(9)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    def __new__(cls,  #106 (line in Coconut source)
        jwkMaterial: KeyMaterial,  #107 (line in Coconut source)
        jwkUse: Maybe[KeyUse]=nothing,  #108 (line in Coconut source)
        jwkKeyOps: Maybe[_coconut.typing.Sequence[KeyOp]]=nothing,  #109 (line in Coconut source)
        jwkAlg: Maybe[JWKAlg]=nothing,  #110 (line in Coconut source)
        jwkKid: Maybe[str]=nothing,  #111 (line in Coconut source)
        jwkX5u: Maybe[str]=nothing,  #112 (line in Coconut source)
        jwkX5c: Maybe[_coconut.typing.Sequence[SignedCertificate]]=nothing,  #113 (line in Coconut source)
        jwkX5t: Maybe[bytes]=nothing,  #114 (line in Coconut source)
        jwkX5tS256: Maybe[bytes]=nothing):  #115 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (jwkMaterial, jwkUse, jwkKeyOps, jwkAlg, jwkKid, jwkX5u, jwkX5c, jwkX5t, jwkX5tS256))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #106 (line in Coconut source)
        _field_defaults = {"jwkUse": __new__.__defaults__[0], "jwkKeyOps": __new__.__defaults__[1], "jwkAlg": __new__.__defaults__[2], "jwkKid": __new__.__defaults__[3], "jwkX5u": __new__.__defaults__[4], "jwkX5c": __new__.__defaults__[5], "jwkX5t": __new__.__defaults__[6], "jwkX5tS256": __new__.__defaults__[7]}  #106 (line in Coconut source)
    __record_syntax__ = True  #127 (line in Coconut source)

    @_coconut_tco  #129 (line in Coconut source)
    def __asPublicKey__(self) -> Maybe[JWK]:  #129 (line in Coconut source)
        return _coconut_tail_call_of(asPublicKey(self.jwkMaterial).__fmap__)(  #130 (line in Coconut source)
            lambda material: self._replace(jwkMaterial=material))  #131 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #134 (line in Coconut source)
        return _coconut_tail_call_of(_A.Object)(frozendict({  #134 (line in Coconut source)
            **T.cast(_A.Object, self.jwkMaterial.__toJSON__()).items,  #135 (line in Coconut source)
            **{name: _A.toJSON(x.x) for name, x in _others(self) if (isinstance)(x, Just)}}))  #136 (line in Coconut source)


    @staticmethod  #139 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, JWK]:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("JWK", _jwk, v)  #140 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jwkMaterial', 'jwkUse', 'jwkKeyOps', 'jwkAlg', 'jwkKid', 'jwkX5u', 'jwkX5c', 'jwkX5t', 'jwkX5tS256'))  #140 (line in Coconut source)

def _others(key: JWK) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[T.Any]])]:  #143 (line in Coconut source)
    return [("use", key.jwkUse),  #144 (line in Coconut source)
        ("key_ops", key.jwkKeyOps),  #145 (line in Coconut source)
        ("alg", key.jwkAlg),  #146 (line in Coconut source)
        ("kid", key.jwkKid),  #147 (line in Coconut source)
        ("x5u", key.jwkX5u),  #148 (line in Coconut source)
        ("x5c", key.jwkX5c.__fmap__(_coconut_base_compose(_coconut_builtin_partial(map, certificateText), (list, 0, False)))),  #149 (line in Coconut source)
        ("x5t", key.jwkX5t.__fmap__(base64url)),  #150 (line in Coconut source)
        ("x5t#S256", key.jwkX5tS256.__fmap__(base64url))]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_others)  #143 (line in Coconut source)


@do  #155 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
async def _jwk(o: T.Mapping[str, _A.Value]) -> Either[str, JWK]:  #156 (line in Coconut source)
    material = await _A.parseJSON(KeyMaterial, _A.Object(o))  #157 (line in Coconut source)
    use = await _A.fieldMaybe(o, "use", KeyUse)  #158 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[KeyOp]  #159 (line in Coconut source)
    ops = await _A.fieldMaybe(o, "key_ops", _coconut.Annotated['_coconut.typing.Sequence[KeyOp]', _coconut_type_expr_0])  #159 (line in Coconut source)
    alg = await _A.fieldMaybe(o, "alg", JWKAlg)  #160 (line in Coconut source)
    kid = await _A.fieldMaybe(o, "kid", str)  #161 (line in Coconut source)
    x5u = await _A.fieldMaybe(o, "x5u", str)  #162 (line in Coconut source)
    x5c = await _A.explicitParseFieldMaybe(certificates, o, "x5c")  #163 (line in Coconut source)
    x5t = await _A.explicitParseFieldMaybe(octets, o, "x5t")  #164 (line in Coconut source)
    x5tS256 = await _A.explicitParseFieldMaybe(octets, o, "x5t#S256")  #165 (line in Coconut source)
    key = JWK(material, use, ops, alg, kid, x5u, x5c, x5t, x5tS256)  #166 (line in Coconut source)
    return (  #167 (line in Coconut source)
        Right(key)  #168 (line in Coconut source)
        if maybe(True, lambda certs: _matches(key, certs[0]), x5c)  #169 (line in Coconut source)
        else Left('X.509 cert in "x5c" param does not match key'))  #170 (line in Coconut source)



def _matches(key: JWK, certificate: SignedCertificate) -> bool:  #174 (line in Coconut source)
    _coconut_case_match_to_0 = fromX509Certificate(certificate)  #175 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #176 (line in Coconut source)
    if TYPE_CHECKING:  #176 (line in Coconut source)
        _coconut_match_set_name_other = _coconut.unmatched  #176 (line in Coconut source)
        other = _coconut.unmatched  #176 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #176 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #176 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_match_temp_6[0]  #176 (line in Coconut source)
            _coconut_case_match_check_0 = True  #176 (line in Coconut source)
    if _coconut_case_match_check_0:  #176 (line in Coconut source)
        other = _coconut_match_set_name_other  #176 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #176 (line in Coconut source)
        return asPublicKey(key.jwkMaterial) == asPublicKey(other.jwkMaterial)  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #178 (line in Coconut source)
        return False  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #174 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def setJWKX5c(certs: Maybe[_coconut.typing.Sequence[SignedCertificate]], key: JWK) -> Maybe[JWK]:  #182 (line in Coconut source)
    """
    setJWKX5c :: Maybe (NonEmpty SignedCertificate) -> JWK -> Maybe JWK
    -- Nothing if the first isn't a certificate of this key
    """  #186 (line in Coconut source)
    if maybe(True, lambda cs: _matches(key, cs[0]), certs):  #189 (line in Coconut source)
        return _coconut_tail_call_of(Just)(key._replace(jwkX5c=certs))  #188 (line in Coconut source)
    return nothing  #190 (line in Coconut source)


# Making keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setJWKX5c)  #182 (line in Coconut source)


def fromKeyMaterial(material: KeyMaterial) -> JWK:  #197 (line in Coconut source)
    """fromKeyMaterial :: KeyMaterial -> JWK"""  #198 (line in Coconut source)
    return JWK(material)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromKeyMaterial)  #197 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def genJWK(param: KeyMaterialGenParam) -> IO[JWK]:  #202 (line in Coconut source)
    """
    genJWK :: MonadRandom m => KeyMaterialGenParam -> m JWK
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(genKeyMaterial(param).__fmap__)(JWK)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genJWK)  #202 (line in Coconut source)


def fromRSA(key: PrivateKey) -> JWK:  #209 (line in Coconut source)
    """fromRSA :: PrivateKey -> JWK"""  #210 (line in Coconut source)
    return JWK(RSAKeyMaterial(toRSAKeyParameters(key)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRSA)  #209 (line in Coconut source)


def fromRSAPublic(key: PublicKey) -> JWK:  #214 (line in Coconut source)
    """fromRSAPublic :: PublicKey -> JWK"""  #215 (line in Coconut source)
    return JWK(RSAKeyMaterial(toRSAPublicKeyParameters(key)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRSAPublic)  #214 (line in Coconut source)


def fromOctets(b: ByteArrayAccess) -> JWK:  #219 (line in Coconut source)
    """
    fromOctets :: Cons s s Word8 Word8 => s -> JWK
    -- a secret that both sides know
    """  #223 (line in Coconut source)
    return JWK(OctKeyMaterial(OctKeyParameters(ScrubbedBytes(convert(b)))))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOctets)  #219 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def fromX509PubKey(key: PubKey) -> Either[Error, JWK]:  #227 (line in Coconut source)
        """
    fromX509PubKey :: (AsError e, MonadError e m) => PubKey -> m JWK
    -- from one that readPubKeyFileFromMemory gives
    """  #227 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #227 (line in Coconut source)
            if _coconut.isinstance(key, _coconut.unhandled_data_type(PubKeyRSA, 1)[0] or PubKeyRSA) or _coconut.isinstance(key, _coconut.unhandled_data_type(PubKeyEC, 2)[0] or PubKeyEC) or _coconut.isinstance(key, _coconut.unhandled_data_type(PubKeyX25519, 1)[0] or PubKeyX25519) or _coconut.isinstance(key, _coconut.unhandled_data_type(PubKeyX448, 1)[0] or PubKeyX448) or _coconut.isinstance(key, _coconut.unhandled_data_type(PubKeyEd25519, 1)[0] or PubKeyEd25519) or _coconut.isinstance(key, _coconut.unhandled_data_type(PubKeyEd448, 1)[0] or PubKeyEd448) or _coconut.isinstance(key, _coconut.unhandled_data_type(PubKeyUnknown, 2)[0] or PubKeyUnknown):  #227 (line in Coconut source)
                pass  #227 (line in Coconut source)
            else:  #227 (line in Coconut source)
                _coconut.match_must_be_total(key)  #227 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PubKeyRSA, 'PubKeyRSA', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PubKeyEC, 'PubKeyEC', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, PubKeyX25519, 'PubKeyX25519', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, PubKeyX448, 'PubKeyX448', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, PubKeyEd25519, 'PubKeyEd25519', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, PubKeyEd448, 'PubKeyEd448', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, PubKeyUnknown, 'PubKeyUnknown', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        if _coconut.isinstance(key, PubKeyRSA):  #233 (line in Coconut source)
            _coconut_case_k_0 = _coconut.data_fields_tuple(_coconut.fields_of(PubKeyRSA)(key))[0]  #233 (line in Coconut source)
            return Right(fromRSAPublic(_coconut_case_k_0))  #233 (line in Coconut source)
        if _coconut.isinstance(key, PubKeyEC):  #234 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(PubKeyEC)(key))[0]  #234 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(PubKeyEC)(key))[1]  #234 (line in Coconut source)
            return (ecParametersFromX509(name, b).__fmap__(_coconut_base_compose(ECKeyMaterial, (JWK, 0, False))))  #235 (line in Coconut source)
        if _coconut.isinstance(key, PubKeyX25519):  #237 (line in Coconut source)
            _coconut_case_k_1 = _coconut.data_fields_tuple(_coconut.fields_of(PubKeyX25519)(key))[0]  #237 (line in Coconut source)
            return Right(JWK(OKPKeyMaterial(X25519Key(_coconut_case_k_1))))  #237 (line in Coconut source)
        if _coconut.isinstance(key, PubKeyX448):  #238 (line in Coconut source)
            _coconut_case_k_2 = _coconut.data_fields_tuple(_coconut.fields_of(PubKeyX448)(key))[0]  #238 (line in Coconut source)
            return Right(JWK(OKPKeyMaterial(X448Key(_coconut_case_k_2))))  #238 (line in Coconut source)
        if _coconut.isinstance(key, PubKeyEd25519):  #239 (line in Coconut source)
            _coconut_case_k_3 = _coconut.data_fields_tuple(_coconut.fields_of(PubKeyEd25519)(key))[0]  #239 (line in Coconut source)
            return Right(JWK(OKPKeyMaterial(Ed25519Key(_coconut_case_k_3))))  #239 (line in Coconut source)
        if _coconut.isinstance(key, PubKeyEd448):  #240 (line in Coconut source)
            _coconut_case_k_4 = _coconut.data_fields_tuple(_coconut.fields_of(PubKeyEd448)(key))[0]  #240 (line in Coconut source)
            return Right(JWK(OKPKeyMaterial(Ed448Key(_coconut_case_k_4))))  #240 (line in Coconut source)
        if _coconut.isinstance(key, PubKeyUnknown):  #241 (line in Coconut source)
            return Left(KeyMismatch("X.509 key type not supported"))  #241 (line in Coconut source)


        raise _coconut.NotImplementedError  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('1 key', {"key": 'PubKey', "return": 'Either[Error, JWK]'})  #227 (line in Coconut source)
    def fromX509PubKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """
    fromX509PubKey :: (AsError e, MonadError e m) => PubKey -> m JWK
    -- from one that readPubKeyFileFromMemory gives
    """  #227 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        if not _coconut_match_check_2:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, PubKeyRSA if TYPE_CHECKING or _coconut_type(PubKeyRSA) is _coconut_type else _coconut_checkable(PubKeyRSA)):  #233 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, PubKeyRSA, 'PubKeyRSA', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_8[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_2 = True  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #233 (line in Coconut source)
                        _coconut_match_check_2 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_7, PubKeyRSA, 'PubKeyRSA', 1, ())  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                k = _coconut_match_set_name_k  #233 (line in Coconut source)

                return _coconut_tail_call_of(Right)(fromRSAPublic(k))  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, PubKeyEC if TYPE_CHECKING or _coconut_type(PubKeyEC) is _coconut_type else _coconut_checkable(PubKeyEC)):  #234 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, PubKeyEC, 'PubKeyEC', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[0]  #234 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_10[1]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_2 = True  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #234 (line in Coconut source)
                        _coconut_match_check_2 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, PubKeyEC, 'PubKeyEC', 2, ())  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)
                name = _coconut_match_set_name_name  #234 (line in Coconut source)
                b = _coconut_match_set_name_b  #234 (line in Coconut source)

                return _coconut_tail_call_of(ecParametersFromX509(name, b).__fmap__)(_coconut_base_compose(ECKeyMaterial, (JWK, 0, False)))  #235 (line in Coconut source)

        if not _coconut_match_check_2:  #237 (line in Coconut source)
            if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, PubKeyX25519 if TYPE_CHECKING or _coconut_type(PubKeyX25519) is _coconut_type else _coconut_checkable(PubKeyX25519)):  #237 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, PubKeyX25519, 'PubKeyX25519', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #237 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_12[0]  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_2 = True  #237 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #237 (line in Coconut source)
                        _coconut_match_check_2 = None  #237 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, PubKeyX25519, 'PubKeyX25519', 1, ())  #237 (line in Coconut source)
            if _coconut_match_check_2:  #237 (line in Coconut source)
                k = _coconut_match_set_name_k  #237 (line in Coconut source)

                return _coconut_tail_call_of(Right)(JWK(OKPKeyMaterial(X25519Key(k))))  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, PubKeyX448 if TYPE_CHECKING or _coconut_type(PubKeyX448) is _coconut_type else _coconut_checkable(PubKeyX448)):  #238 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, PubKeyX448, 'PubKeyX448', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_14[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_2 = True  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #238 (line in Coconut source)
                        _coconut_match_check_2 = None  #238 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, PubKeyX448, 'PubKeyX448', 1, ())  #238 (line in Coconut source)
            if _coconut_match_check_2:  #238 (line in Coconut source)
                k = _coconut_match_set_name_k  #238 (line in Coconut source)

                return _coconut_tail_call_of(Right)(JWK(OKPKeyMaterial(X448Key(k))))  #238 (line in Coconut source)

        if not _coconut_match_check_2:  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, PubKeyEd25519 if TYPE_CHECKING or _coconut_type(PubKeyEd25519) is _coconut_type else _coconut_checkable(PubKeyEd25519)):  #239 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, PubKeyEd25519, 'PubKeyEd25519', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_16[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_2 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #239 (line in Coconut source)
                        _coconut_match_check_2 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, PubKeyEd25519, 'PubKeyEd25519', 1, ())  #239 (line in Coconut source)
            if _coconut_match_check_2:  #239 (line in Coconut source)
                k = _coconut_match_set_name_k  #239 (line in Coconut source)

                return _coconut_tail_call_of(Right)(JWK(OKPKeyMaterial(Ed25519Key(k))))  #239 (line in Coconut source)

        if not _coconut_match_check_2:  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, PubKeyEd448 if TYPE_CHECKING or _coconut_type(PubKeyEd448) is _coconut_type else _coconut_checkable(PubKeyEd448)):  #240 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, PubKeyEd448, 'PubKeyEd448', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_18[0]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_2 = True  #240 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #240 (line in Coconut source)
                        _coconut_match_check_2 = None  #240 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_17, PubKeyEd448, 'PubKeyEd448', 1, ())  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)
                k = _coconut_match_set_name_k  #240 (line in Coconut source)

                return _coconut_tail_call_of(Right)(JWK(OKPKeyMaterial(Ed448Key(k))))  #240 (line in Coconut source)

        if not _coconut_match_check_2:  #241 (line in Coconut source)
            if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, PubKeyUnknown if TYPE_CHECKING or _coconut_type(PubKeyUnknown) is _coconut_type else _coconut_checkable(PubKeyUnknown)):  #241 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, PubKeyUnknown, 'PubKeyUnknown', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_2 = True  #241 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #241 (line in Coconut source)
                        _coconut_match_check_2 = None  #241 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, PubKeyUnknown, 'PubKeyUnknown', 2, ())  #241 (line in Coconut source)
            if _coconut_match_check_2:  #241 (line in Coconut source)

                return _coconut_tail_call_of(Left)(KeyMismatch("X.509 key type not supported"))  #241 (line in Coconut source)



        if not _coconut_match_check_2:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromX509PubKey', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #227 (line in Coconut source)




if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def fromX509PrivKey(key: PrivKey) -> Either[Error, JWK]:  #244 (line in Coconut source)
        """
    fromX509PrivKey :: (AsError e, MonadError e m) => PrivKey -> m JWK
    -- from one that readKeyFileFromMemory gives
    """  #244 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #244 (line in Coconut source)
            if _coconut.isinstance(key, _coconut.unhandled_data_type(PrivKeyRSA, 1)[0] or PrivKeyRSA) or _coconut.isinstance(key, _coconut.unhandled_data_type(PrivKeyEC, 2)[0] or PrivKeyEC) or _coconut.isinstance(key, _coconut.unhandled_data_type(PrivKeyX25519, 1)[0] or PrivKeyX25519) or _coconut.isinstance(key, _coconut.unhandled_data_type(PrivKeyX448, 1)[0] or PrivKeyX448) or _coconut.isinstance(key, _coconut.unhandled_data_type(PrivKeyEd25519, 1)[0] or PrivKeyEd25519) or _coconut.isinstance(key, _coconut.unhandled_data_type(PrivKeyEd448, 1)[0] or PrivKeyEd448):  #244 (line in Coconut source)
                pass  #244 (line in Coconut source)
            else:  #244 (line in Coconut source)
                _coconut.match_must_be_total(key)  #244 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, PrivKeyEC, 'PrivKeyEC', 2)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, PrivKeyX25519, 'PrivKeyX25519', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, PrivKeyX448, 'PrivKeyX448', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, PrivKeyEd25519, 'PrivKeyEd25519', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, PrivKeyEd448, 'PrivKeyEd448', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        if _coconut.isinstance(key, PrivKeyRSA):  #250 (line in Coconut source)
            _coconut_case_k_5 = _coconut.data_fields_tuple(_coconut.fields_of(PrivKeyRSA)(key))[0]  #250 (line in Coconut source)
            return Right(fromRSA(_coconut_case_k_5))  #250 (line in Coconut source)
        if _coconut.isinstance(key, PrivKeyEC):  #251 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(PrivKeyEC)(key))[0]  #251 (line in Coconut source)
            d = _coconut.data_fields_tuple(_coconut.fields_of(PrivKeyEC)(key))[1]  #251 (line in Coconut source)
            return ecParametersFromX509Priv(name, d).__fmap__(_coconut_base_compose(ECKeyMaterial, (JWK, 0, False)))  #252 (line in Coconut source)
        if _coconut.isinstance(key, PrivKeyX25519):  #253 (line in Coconut source)
            _coconut_case_k_6 = _coconut.data_fields_tuple(_coconut.fields_of(PrivKeyX25519)(key))[0]  #253 (line in Coconut source)
            return Right(JWK(OKPKeyMaterial(X25519Key(_Curve25519.toPublic(_coconut_case_k_6), Just(_coconut_case_k_6)))))  #254 (line in Coconut source)
        if _coconut.isinstance(key, PrivKeyX448):  #255 (line in Coconut source)
            _coconut_case_k_7 = _coconut.data_fields_tuple(_coconut.fields_of(PrivKeyX448)(key))[0]  #255 (line in Coconut source)
            return Right(JWK(OKPKeyMaterial(X448Key(_Curve448.toPublic(_coconut_case_k_7), Just(_coconut_case_k_7)))))  #256 (line in Coconut source)
        if _coconut.isinstance(key, PrivKeyEd25519):  #257 (line in Coconut source)
            _coconut_case_k_8 = _coconut.data_fields_tuple(_coconut.fields_of(PrivKeyEd25519)(key))[0]  #257 (line in Coconut source)
            return Right(JWK(OKPKeyMaterial(Ed25519Key(_Ed25519.toPublic(_coconut_case_k_8), Just(_coconut_case_k_8)))))  #258 (line in Coconut source)
        if _coconut.isinstance(key, PrivKeyEd448):  #259 (line in Coconut source)
            _coconut_case_k_9 = _coconut.data_fields_tuple(_coconut.fields_of(PrivKeyEd448)(key))[0]  #259 (line in Coconut source)
            return Right(JWK(OKPKeyMaterial(Ed448Key(_Ed448.toPublic(_coconut_case_k_9), Just(_coconut_case_k_9)))))  #260 (line in Coconut source)


        raise _coconut.NotImplementedError  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('1 key', {"key": 'PrivKey', "return": 'Either[Error, JWK]'})  #244 (line in Coconut source)
    def fromX509PrivKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """
    fromX509PrivKey :: (AsError e, MonadError e m) => PrivKey -> m JWK
    -- from one that readKeyFileFromMemory gives
    """  #244 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        if not _coconut_match_check_3:  #250 (line in Coconut source)
            if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, PrivKeyRSA if TYPE_CHECKING or _coconut_type(PrivKeyRSA) is _coconut_type else _coconut_checkable(PrivKeyRSA)):  #250 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_22[0]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_3 = True  #250 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #250 (line in Coconut source)
                        _coconut_match_check_3 = None  #250 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_21, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #250 (line in Coconut source)
            if _coconut_match_check_3:  #250 (line in Coconut source)
                k = _coconut_match_set_name_k  #250 (line in Coconut source)

                return _coconut_tail_call_of(Right)(fromRSA(k))  #250 (line in Coconut source)

        if not _coconut_match_check_3:  #251 (line in Coconut source)
            if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, PrivKeyEC if TYPE_CHECKING or _coconut_type(PrivKeyEC) is _coconut_type else _coconut_checkable(PrivKeyEC)):  #251 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, PrivKeyEC, 'PrivKeyEC', 2)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #251 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_24[1]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_3 = True  #251 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #251 (line in Coconut source)
                        _coconut_match_check_3 = None  #251 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_23, PrivKeyEC, 'PrivKeyEC', 2, ())  #251 (line in Coconut source)
            if _coconut_match_check_3:  #251 (line in Coconut source)
                name = _coconut_match_set_name_name  #251 (line in Coconut source)
                d = _coconut_match_set_name_d  #251 (line in Coconut source)

                return _coconut_tail_call_of(ecParametersFromX509Priv(name, d).__fmap__)(_coconut_base_compose(ECKeyMaterial, (JWK, 0, False)))  #252 (line in Coconut source)

        if not _coconut_match_check_3:  #253 (line in Coconut source)
            if _coconut_match_args_len == 1:  #253 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, PrivKeyX25519 if TYPE_CHECKING or _coconut_type(PrivKeyX25519) is _coconut_type else _coconut_checkable(PrivKeyX25519)):  #253 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, PrivKeyX25519, 'PrivKeyX25519', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #253 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_26[0]  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_3 = True  #253 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #253 (line in Coconut source)
                        _coconut_match_check_3 = None  #253 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_25, PrivKeyX25519, 'PrivKeyX25519', 1, ())  #253 (line in Coconut source)
            if _coconut_match_check_3:  #253 (line in Coconut source)
                k = _coconut_match_set_name_k  #253 (line in Coconut source)

                return _coconut_tail_call_of(Right)(JWK(OKPKeyMaterial(X25519Key(_Curve25519.toPublic(k), Just(k)))))  #254 (line in Coconut source)

        if not _coconut_match_check_3:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, PrivKeyX448 if TYPE_CHECKING or _coconut_type(PrivKeyX448) is _coconut_type else _coconut_checkable(PrivKeyX448)):  #255 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, PrivKeyX448, 'PrivKeyX448', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_28[0]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_3 = True  #255 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #255 (line in Coconut source)
                        _coconut_match_check_3 = None  #255 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_27, PrivKeyX448, 'PrivKeyX448', 1, ())  #255 (line in Coconut source)
            if _coconut_match_check_3:  #255 (line in Coconut source)
                k = _coconut_match_set_name_k  #255 (line in Coconut source)

                return _coconut_tail_call_of(Right)(JWK(OKPKeyMaterial(X448Key(_Curve448.toPublic(k), Just(k)))))  #256 (line in Coconut source)

        if not _coconut_match_check_3:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, PrivKeyEd25519 if TYPE_CHECKING or _coconut_type(PrivKeyEd25519) is _coconut_type else _coconut_checkable(PrivKeyEd25519)):  #257 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, PrivKeyEd25519, 'PrivKeyEd25519', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_30[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_3 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #257 (line in Coconut source)
                        _coconut_match_check_3 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_29, PrivKeyEd25519, 'PrivKeyEd25519', 1, ())  #257 (line in Coconut source)
            if _coconut_match_check_3:  #257 (line in Coconut source)
                k = _coconut_match_set_name_k  #257 (line in Coconut source)

                return _coconut_tail_call_of(Right)(JWK(OKPKeyMaterial(Ed25519Key(_Ed25519.toPublic(k), Just(k)))))  #258 (line in Coconut source)

        if not _coconut_match_check_3:  #259 (line in Coconut source)
            if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, PrivKeyEd448 if TYPE_CHECKING or _coconut_type(PrivKeyEd448) is _coconut_type else _coconut_checkable(PrivKeyEd448)):  #259 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, PrivKeyEd448, 'PrivKeyEd448', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #259 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_32[0]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_3 = True  #259 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #259 (line in Coconut source)
                        _coconut_match_check_3 = None  #259 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_31, PrivKeyEd448, 'PrivKeyEd448', 1, ())  #259 (line in Coconut source)
            if _coconut_match_check_3:  #259 (line in Coconut source)
                k = _coconut_match_set_name_k  #259 (line in Coconut source)

                return _coconut_tail_call_of(Right)(JWK(OKPKeyMaterial(Ed448Key(_Ed448.toPublic(k), Just(k)))))  #260 (line in Coconut source)



        if not _coconut_match_check_3:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromX509PrivKey', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #244 (line in Coconut source)




@_coconut_tco  #263 (line in Coconut source)
def fromX509Certificate(certificate: SignedCertificate) -> Either[Error, JWK]:  #263 (line in Coconut source)
    """
    fromX509Certificate :: (AsError e, MonadError e m) => SignedCertificate -> m JWK
    -- a certificate's key, whoever signed the certificate
    """  #267 (line in Coconut source)
    try:  #268 (line in Coconut source)
        key = certPubKey(certificate)  #269 (line in Coconut source)
    except ValueError:  #270 (line in Coconut source)
        return _coconut_tail_call_of(Left)(KeyMismatch("not an X.509 certificate"))  #271 (line in Coconut source)
    return _coconut_tail_call_of(fromX509PubKey(key).__fmap__)(_coconut.operator.methodcaller("_replace", jwkX5c=Just([certificate,])))  #272 (line in Coconut source)


# Several keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromX509Certificate)  #263 (line in Coconut source)


class JWKSet(_coconut.NamedTuple("JWKSet", [("keys", '_coconut.typing.Sequence[JWK]')])):  #278 (line in Coconut source)
    """
    newtype JWKSet = JWKSet [JWK]
    -- such as a server publishes, in its /.well-known/jwks.json
    """  #282 (line in Coconut source)

    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('keys',)  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        keys: _coconut.typing.Sequence[JWK]  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)

    def __mappend__(self, other: JWKSet) -> JWKSet:  #284 (line in Coconut source)
        return JWKSet([*self.keys, *other.keys])  #284 (line in Coconut source)


    @staticmethod  #286 (line in Coconut source)
    def __mempty__() -> JWKSet:  #287 (line in Coconut source)
        return JWKSet([])  #287 (line in Coconut source)


    @_coconut_tco  #289 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #289 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([("keys", list(self.keys)),])  #289 (line in Coconut source)


    @staticmethod  #291 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, JWKSet]:  #292 (line in Coconut source)
        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[JWK]  #294 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)(  #293 (line in Coconut source)
            "JWKSet", lambda o: _A.field(o, "keys", _coconut.Annotated['_coconut.typing.Sequence[JWK]', _coconut_type_expr_1]).__fmap__(JWKSet), v)  #294 (line in Coconut source)


    # Which algorithm to use:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #293 (line in Coconut source)

if TYPE_CHECKING:  #301 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    def checkJWK(key: JWK) -> Either[Error, Unit]:  #301 (line in Coconut source)
        """
    checkJWK :: (MonadError e m, AsError e) => JWK -> m ()
    -- whether it's large enough
    """  #301 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, RSAKeyMaterial, 'RSAKeyMaterial', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, OctKeyMaterial, 'OctKeyMaterial', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, OctKeyParameters, 'OctKeyParameters', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        if _coconut.isinstance(key, JWK) and _coconut.isinstance(key.jwkMaterial, RSAKeyMaterial) and _coconut.bool():  #307 (line in Coconut source)
            _coconut_case_k_10 = _coconut.data_fields_tuple(_coconut.fields_of(RSAKeyMaterial)(key.jwkMaterial))[0]  #307 (line in Coconut source)
            if _coconut_case_k_10.rsaN < 2**2040:  #307 (line in Coconut source)
                return Left(KeySizeTooSmall())  #307 (line in Coconut source)
        if _coconut.isinstance(key, JWK) and _coconut.isinstance(key.jwkMaterial, OctKeyMaterial) and _coconut.bool():  #308 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(OctKeyMaterial)(key.jwkMaterial))[0]  #308 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, OctKeyParameters)  #308 (line in Coconut source)
            _coconut_case_k_11 = _coconut.data_fields_tuple(_coconut.fields_of(OctKeyParameters)(_coconut_case_item_2))[0]  #308 (line in Coconut source)
            if len(_coconut_case_k_11) < 32:  #308 (line in Coconut source)
                return Left(  #308 (line in Coconut source)
                    KeySizeTooSmall())  #309 (line in Coconut source)
        return Right(())  #311 (line in Coconut source)


else:  #301 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    @_coconut_match_params('1 key', {"key": 'JWK', "return": 'Either[Error, Unit]'})  #301 (line in Coconut source)
    def checkJWK(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #301 (line in Coconut source)
        """
    checkJWK :: (MonadError e m, AsError e) => JWK -> m ()
    -- whether it's large enough
    """  #301 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #301 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #301 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #301 (line in Coconut source)
        if not _coconut_match_check_4:  #307 (line in Coconut source)
            if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, JWK if TYPE_CHECKING or _coconut_type(JWK) is _coconut_type else _coconut_checkable(JWK)):  #307 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, JWK, 'JWK', 1)  #307 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #307 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #307 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_35, RSAKeyMaterial if TYPE_CHECKING or _coconut_type(RSAKeyMaterial) is _coconut_type else _coconut_checkable(RSAKeyMaterial)):  #307 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, RSAKeyMaterial, 'RSAKeyMaterial', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #307 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_match_temp_36[0]  #307 (line in Coconut source)
                                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                    _coconut_match_check_4 = True  #307 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #307 (line in Coconut source)
                                _coconut_match_check_4 = None  #307 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_35, RSAKeyMaterial, 'RSAKeyMaterial', 1, ())  #307 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #307 (line in Coconut source)
                        _coconut_match_check_4 = None  #307 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_33, JWK, 'JWK', 1, ())  #307 (line in Coconut source)
            if _coconut_match_check_4:  #307 (line in Coconut source)
                k = _coconut_match_set_name_k  #307 (line in Coconut source)
                if k.rsaN < 2**2040:  #307 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(KeySizeTooSmall())  #307 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut_match_check_4 = False  #307 (line in Coconut source)

        if not _coconut_match_check_4:  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, JWK if TYPE_CHECKING or _coconut_type(JWK) is _coconut_type else _coconut_checkable(JWK)):  #308 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, JWK, 'JWK', 1)  #308 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #308 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #308 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_39, OctKeyMaterial if TYPE_CHECKING or _coconut_type(OctKeyMaterial) is _coconut_type else _coconut_checkable(OctKeyMaterial)):  #308 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, OctKeyMaterial, 'OctKeyMaterial', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                            if _coconut_match_temp_40 is not None:  #308 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_temp_40[0]  #308 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_41, OctKeyParameters if TYPE_CHECKING or _coconut_type(OctKeyParameters) is _coconut_type else _coconut_checkable(OctKeyParameters)):  #308 (line in Coconut source)
                                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, OctKeyParameters, 'OctKeyParameters', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                                    if _coconut_match_temp_42 is not None:  #308 (line in Coconut source)
                                        _coconut_match_set_name_k = _coconut_match_temp_42[0]  #308 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                            _coconut_match_check_4 = True  #308 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #308 (line in Coconut source)
                                        _coconut_match_check_4 = None  #308 (line in Coconut source)
                                        _coconut_match_left_out_4 = (_coconut_match_temp_41, OctKeyParameters, 'OctKeyParameters', 1, ())  #308 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #308 (line in Coconut source)
                                _coconut_match_check_4 = None  #308 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_39, OctKeyMaterial, 'OctKeyMaterial', 1, ())  #308 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #308 (line in Coconut source)
                        _coconut_match_check_4 = None  #308 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_37, JWK, 'JWK', 1, ())  #308 (line in Coconut source)
            if _coconut_match_check_4:  #308 (line in Coconut source)
                k = _coconut_match_set_name_k  #308 (line in Coconut source)
                if len(k) < 32:  #308 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #308 (line in Coconut source)
                        KeySizeTooSmall())  #309 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    _coconut_match_check_4 = False  #308 (line in Coconut source)

        if not _coconut_match_check_4:  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_4 = True  #311 (line in Coconut source)
            if _coconut_match_check_4:  #311 (line in Coconut source)

                return _coconut_tail_call_of(Right)(())  #311 (line in Coconut source)



        if not _coconut_match_check_4:  #301 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def checkJWK', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #301 (line in Coconut source)




if TYPE_CHECKING:  #314 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    def _algorithms_for(key: KeyMaterial) -> Either[Error, _coconut.typing.Sequence[Alg]]:  #314 (line in Coconut source)
        """What a key can sign with, the best first."""  #314 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #314 (line in Coconut source)
            if _coconut.isinstance(key, _coconut.unhandled_data_type(ECKeyMaterial, 1)[0] or ECKeyMaterial) or _coconut.isinstance(key, _coconut.unhandled_data_type(RSAKeyMaterial, 1)[0] or RSAKeyMaterial) or _coconut.isinstance(key, _coconut.unhandled_data_type(OKPKeyMaterial, 1)[0] or OKPKeyMaterial):  #314 (line in Coconut source)
                pass  #314 (line in Coconut source)
            elif _coconut.isinstance(key, _coconut.unhandled_data_type(OctKeyMaterial, 1)[0] or OctKeyMaterial):  #314 (line in Coconut source)
                _coconut.match_unhandled(key)  #314 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(OctKeyMaterial)(key))[0]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(OctKeyParameters, 1)[0] or OctKeyParameters):  #314 (line in Coconut source)
                    pass  #314 (line in Coconut source)
                else:  #314 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #314 (line in Coconut source)
            else:  #314 (line in Coconut source)
                _coconut.match_must_be_total(key)  #314 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, ECKeyMaterial, 'ECKeyMaterial', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, RSAKeyMaterial, 'RSAKeyMaterial', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, OctKeyMaterial, 'OctKeyMaterial', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, OctKeyParameters, 'OctKeyParameters', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, OKPKeyMaterial, 'OKPKeyMaterial', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, OKPKeyMaterial, 'OKPKeyMaterial', 1)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        if _coconut.isinstance(key, ECKeyMaterial):  #317 (line in Coconut source)
            _coconut_case_k_12 = _coconut.data_fields_tuple(_coconut.fields_of(ECKeyMaterial)(key))[0]  #317 (line in Coconut source)
            return Right([curveAlgorithm(_coconut_case_k_12.ecCrv),])  #317 (line in Coconut source)
        if _coconut.isinstance(key, RSAKeyMaterial):  #318 (line in Coconut source)
            _coconut_case_k_13 = _coconut.data_fields_tuple(_coconut.fields_of(RSAKeyMaterial)(key))[0]  #318 (line in Coconut source)
            return (Left(KeySizeTooSmall())  #319 (line in Coconut source)
                if _coconut_case_k_13.rsaN < 2**2040  #320 (line in Coconut source)
                else Right([PS512(), PS384(), PS256(), RS512(), RS384(), RS256()]))  #321 (line in Coconut source)
        if _coconut.isinstance(key, OctKeyMaterial) and _coconut.bool():  #323 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(OctKeyMaterial)(key))[0]  #323 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, OctKeyParameters)  #323 (line in Coconut source)
            _coconut_case_k_14 = _coconut.data_fields_tuple(_coconut.fields_of(OctKeyParameters)(_coconut_case_item_3))[0]  #323 (line in Coconut source)
            return (Left(KeySizeTooSmall())  #324 (line in Coconut source)
                if len(_coconut_case_k_14) < 32  #325 (line in Coconut source)
                else Right([  #326 (line in Coconut source)
                    alg  #327 (line in Coconut source)
                    for alg, size in ((HS512(), 64), (HS384(), 48), (HS256(), 32))  #328 (line in Coconut source)
                    if len(_coconut_case_k_14) >= size]))  #329 (line in Coconut source)
        if _coconut.isinstance(key, OKPKeyMaterial):  #332 (line in Coconut source)
            _coconut_case_k_15 = _coconut_sentinel  #332 (line in Coconut source)
            if (isinstance)(_coconut_case_k_15, (Ed25519Key, Ed448Key)):  #332 (line in Coconut source)
                return Right([EdDSA(),])  #332 (line in Coconut source)
        if _coconut.isinstance(key, OKPKeyMaterial):  #333 (line in Coconut source)
            _coconut_case_k_16 = _coconut_sentinel  #333 (line in Coconut source)
            return Left(KeyMismatch(f"Cannot sign with {type(_coconut_case_k_16).__name__[:-3]} key"))  #334 (line in Coconut source)


        raise _coconut.NotImplementedError  #314 (line in Coconut source)
else:  #314 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    @_coconut_match_params('1 key', {"key": 'KeyMaterial', "return": 'Either[Error, _coconut.typing.Sequence[Alg]]'})  #314 (line in Coconut source)
    def _algorithms_for(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)
        """What a key can sign with, the best first."""  #314 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #314 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
        if not TYPE_CHECKING:  #314 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_sentinel  #314 (line in Coconut source)
        if not _coconut_match_check_5:  #317 (line in Coconut source)
            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, ECKeyMaterial if TYPE_CHECKING or _coconut_type(ECKeyMaterial) is _coconut_type else _coconut_checkable(ECKeyMaterial)):  #317 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, ECKeyMaterial, 'ECKeyMaterial', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_45[0]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_5 = True  #317 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #317 (line in Coconut source)
                        _coconut_match_check_5 = None  #317 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_44, ECKeyMaterial, 'ECKeyMaterial', 1, ())  #317 (line in Coconut source)
            if _coconut_match_check_5:  #317 (line in Coconut source)
                k = _coconut_match_set_name_k  #317 (line in Coconut source)

                return _coconut_tail_call_of(Right)([curveAlgorithm(k.ecCrv),])  #317 (line in Coconut source)

        if not _coconut_match_check_5:  #318 (line in Coconut source)
            if _coconut_match_args_len == 1:  #318 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, RSAKeyMaterial if TYPE_CHECKING or _coconut_type(RSAKeyMaterial) is _coconut_type else _coconut_checkable(RSAKeyMaterial)):  #318 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, RSAKeyMaterial, 'RSAKeyMaterial', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #318 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_47[0]  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_5 = True  #318 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #318 (line in Coconut source)
                        _coconut_match_check_5 = None  #318 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_46, RSAKeyMaterial, 'RSAKeyMaterial', 1, ())  #318 (line in Coconut source)
            if _coconut_match_check_5:  #318 (line in Coconut source)
                k = _coconut_match_set_name_k  #318 (line in Coconut source)

                if k.rsaN < 2**2040:  #320 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(KeySizeTooSmall())  #319 (line in Coconut source)
                return _coconut_tail_call_of(Right)([PS512(), PS384(), PS256(), RS512(), RS384(), RS256()])  #321 (line in Coconut source)

        if not _coconut_match_check_5:  #323 (line in Coconut source)
            if _coconut_match_args_len == 1:  #323 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, OctKeyMaterial if TYPE_CHECKING or _coconut_type(OctKeyMaterial) is _coconut_type else _coconut_checkable(OctKeyMaterial)):  #323 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, OctKeyMaterial, 'OctKeyMaterial', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #323 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49[0]  #323 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_50, OctKeyParameters if TYPE_CHECKING or _coconut_type(OctKeyParameters) is _coconut_type else _coconut_checkable(OctKeyParameters)):  #323 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, OctKeyParameters, 'OctKeyParameters', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                            if _coconut_match_temp_51 is not None:  #323 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_match_temp_51[0]  #323 (line in Coconut source)
                                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                                    _coconut_match_check_5 = True  #323 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #323 (line in Coconut source)
                                _coconut_match_check_5 = None  #323 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_50, OctKeyParameters, 'OctKeyParameters', 1, ())  #323 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #323 (line in Coconut source)
                        _coconut_match_check_5 = None  #323 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_48, OctKeyMaterial, 'OctKeyMaterial', 1, ())  #323 (line in Coconut source)
            if _coconut_match_check_5:  #323 (line in Coconut source)
                k = _coconut_match_set_name_k  #323 (line in Coconut source)

                if len(k) < 32:  #325 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(KeySizeTooSmall())  #324 (line in Coconut source)
                return _coconut_tail_call_of(Right)([  #326 (line in Coconut source)
                        alg  #327 (line in Coconut source)
                        for alg, size in ((HS512(), 64), (HS384(), 48), (HS256(), 32))  #328 (line in Coconut source)
                        if len(k) >= size])  #329 (line in Coconut source)

        if not _coconut_match_check_5:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, OKPKeyMaterial if TYPE_CHECKING or _coconut_type(OKPKeyMaterial) is _coconut_type else _coconut_checkable(OKPKeyMaterial)):  #332 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_52, OKPKeyMaterial, 'OKPKeyMaterial', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_43[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_5 = True  #332 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #332 (line in Coconut source)
                        _coconut_match_check_5 = None  #332 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_52, OKPKeyMaterial, 'OKPKeyMaterial', 1, ())  #332 (line in Coconut source)
            if _coconut_match_check_5:  #332 (line in Coconut source)
                k = _coconut_match_set_name_k  #332 (line in Coconut source)
                if (isinstance)(k, (Ed25519Key, Ed448Key)):  #332 (line in Coconut source)

                    return _coconut_tail_call_of(Right)([EdDSA(),])  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut_match_check_5 = False  #332 (line in Coconut source)

        if not _coconut_match_check_5:  #333 (line in Coconut source)
            if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #333 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_43 is _coconut_match_temp_53 or _coconut.isinstance(_coconut_match_temp_53, OKPKeyMaterial if TYPE_CHECKING or _coconut_type(OKPKeyMaterial) is _coconut_type else _coconut_checkable(OKPKeyMaterial))):  #333 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, OKPKeyMaterial, 'OKPKeyMaterial', 1) if TYPE_CHECKING or _coconut_match_temp_43 is not _coconut_match_temp_53 else _coconut_match_temp_53  # type: _coconut_matched_fields  #333 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #333 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_54[0]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_5 = True  #333 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #333 (line in Coconut source)
                        _coconut_match_check_5 = None  #333 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_53, OKPKeyMaterial, 'OKPKeyMaterial', 1, ())  #333 (line in Coconut source)
            if _coconut_match_check_5:  #333 (line in Coconut source)
                k = _coconut_match_set_name_k  #333 (line in Coconut source)

                return _coconut_tail_call_of(Left)(KeyMismatch(f"Cannot sign with {type(k).__name__[:-3]} key"))  #334 (line in Coconut source)



        if not _coconut_match_check_5:  #314 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _algorithms_for', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #314 (line in Coconut source)




@_coconut_tco  #337 (line in Coconut source)
def _choose(key: JWK, allowed: _coconut.typing.Callable[[Alg], bool]) -> Either[Error, Alg]:  #337 (line in Coconut source)
    return _coconut_tail_call_of(_algorithms_for(key.jwkMaterial).__bind__)(lambda algs: (  #338 (line in Coconut source)
        Right(next(iter(possible)))  #339 (line in Coconut source)
        if (possible := [alg for alg in algs if allowed(alg)])  #340 (line in Coconut source)
        else Left(AlgorithmMismatch("Algorithm negotation failed"))))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #337 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def bestJWSAlg(key: JWK) -> Either[Error, Alg]:  #345 (line in Coconut source)
    """bestJWSAlg :: (MonadError e m, AsError e) => JWK -> m Alg"""  #346 (line in Coconut source)
    return _coconut_tail_call_of(_choose)(key, const(True))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bestJWSAlg)  #345 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def negotiateJWSAlg(key: JWK, allowed: _coconut.typing.Sequence[Alg]) -> Either[Error, Alg]:  #350 (line in Coconut source)
    """
    negotiateJWSAlg :: (MonadError e m, AsError e) => JWK -> NonEmpty Alg -> m Alg
    -- the best one that the other side knows too
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(_choose)(key, (_coconut_complex_partial(_coconut_in, {1: allowed}, 2, ())))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negotiateJWSAlg)  #350 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def thumbprint(alg: HashAlgorithm, key: JWK) -> Digest:  #358 (line in Coconut source)
    """
    thumbprint :: HashAlgorithm a => Getter JWK (Digest a)
    -- a name for a key, which everyone works out in the same way (RFC 7638)
    """  #362 (line in Coconut source)
    _coconut_where_fields_0 = T.cast(_A.Object, key.jwkMaterial.__toJSON__()).items  #368 (line in Coconut source)


    return _coconut_tail_call_of(hashWith)(alg, _A.encode(_A.object([  #363 (line in Coconut source)
        (name, _coconut_where_fields_0[name])  #364 (line in Coconut source)
        for name in ("crv", "e", "k", "kty", "n", "x", "y")  #365 (line in Coconut source)
        if name in _coconut_where_fields_0])))  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(thumbprint)  #358 (line in Coconut source)


__all__ = [  #371 (line in Coconut source)
    "JWKAlg",  #372 (line in Coconut source)
    "JWSAlg",  #373 (line in Coconut source)
    "JWEAlg",  #374 (line in Coconut source)
    "KeyUse",  #375 (line in Coconut source)
    "Sig",  #376 (line in Coconut source)
    "Enc",  #377 (line in Coconut source)
    "KeyOp",  #378 (line in Coconut source)
    "Sign",  #379 (line in Coconut source)
    "Verify",  #380 (line in Coconut source)
    "Encrypt",  #381 (line in Coconut source)
    "Decrypt",  #382 (line in Coconut source)
    "WrapKey",  #383 (line in Coconut source)
    "UnwrapKey",  #384 (line in Coconut source)
    "DeriveKey",  #385 (line in Coconut source)
    "DeriveBits",  #386 (line in Coconut source)
    "JWK",  #387 (line in Coconut source)
    "setJWKX5c",  #388 (line in Coconut source)
    "fromKeyMaterial",  #389 (line in Coconut source)
    "genJWK",  #390 (line in Coconut source)
    "fromRSA",  #391 (line in Coconut source)
    "fromRSAPublic",  #392 (line in Coconut source)
    "fromOctets",  #393 (line in Coconut source)
    "fromX509PubKey",  #394 (line in Coconut source)
    "fromX509PrivKey",  #395 (line in Coconut source)
    "fromX509Certificate",  #396 (line in Coconut source)
    "JWKSet",  #397 (line in Coconut source)
    "checkJWK",  #398 (line in Coconut source)
    "bestJWSAlg",  #399 (line in Coconut source)
    "negotiateJWSAlg",  #400 (line in Coconut source)
    "thumbprint"]  #401 (line in Coconut source)
__all__.extend(_JWK.__all__)  # NOQA (re-exported; pyright reads this form)  #403 (line in Coconut source)
