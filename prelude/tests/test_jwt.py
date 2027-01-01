#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd1eae3b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_jwt.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Web.JWT, with the jwt package's own tokens."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from fractions import Fraction  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude.base.classes import mappend  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generate  #11 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #12 (line in Coconut source)
import prelude.Data.Aeson as A  #13 (line in Coconut source)
from prelude.Data.Aeson import Bool  #14 (line in Coconut source)
from prelude.Data.Aeson import String  #14 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #15 (line in Coconut source)
from prelude.Data.Maybe import isJust  #15 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #16 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #17 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import getPOSIXTime  #18 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #19 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #19 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #19 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #19 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #19 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #19 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheck  #19 (line in Coconut source)
from prelude.Test.QuickCheck import withMaxSuccess  #19 (line in Coconut source)
import prelude.Web.JWT as JWT  #29 (line in Coconut source)
from prelude.Web.JWT import ClaimsMap  #30 (line in Coconut source)
from prelude.Web.JWT import HS256  #30 (line in Coconut source)
from prelude.Web.JWT import JOSEHeader  #30 (line in Coconut source)
from prelude.Web.JWT import JWTClaimsSet  #30 (line in Coconut source)
from prelude.Web.JWT import RS256  #30 (line in Coconut source)
from prelude.Web.JWT import Signature  #30 (line in Coconut source)
from prelude.Web.JWT import hmacSecret  #30 (line in Coconut source)
from prelude.Web.JWT import numericDate  #30 (line in Coconut source)
from prelude.Web.JWT import stringOrURI  #30 (line in Coconut source)
from prelude.Web.JWT import toVerify  #30 (line in Coconut source)


ruby_token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzb21lIjoicGF5bG9hZCJ9.Joh1R2dYzkRvDkqv3sygm5YyK8Gi4ShZqbhK2gxcs2U"  #44 (line in Coconut source)
secret = toVerify(hmacSecret("secret"))  #45 (line in Coconut source)
root = ClaimsMap(frozendict({"http://example.com/is_root": Bool(True)}))  #46 (line in Coconut source)


def test_encode():  #49 (line in Coconut source)
    claims = JWTClaimsSet(iss=stringOrURI("Foo"), unregisteredClaims=root)  #50 (line in Coconut source)
    assert JWT.encodeSigned(hmacSecret("secret-key"), JOSEHeader(), claims) == (  #51 (line in Coconut source)
        "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9"  #52 (line in Coconut source)
        + ".eyJpc3MiOiJGb28iLCJodHRwOi8vZXhhbXBsZS5jb20vaXNfcm9vdCI6dHJ1ZX0"  #53 (line in Coconut source)
        + ".9uim_nuzFyiZ3qqJrzZRieGTOLRNOYlYvmhrqg8KYfQ")  #54 (line in Coconut source)
    assert JWT.encodeUnsigned(claims._replace(iat=numericDate(1394700934)), JOSEHeader()) == (  #56 (line in Coconut source)
        "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9"  #57 (line in Coconut source)
        + ".eyJpc3MiOiJGb28iLCJpYXQiOjEzOTQ3MDA5MzQsImh0dHA6Ly9leGFtcGxlLmNvbS9pc19yb290Ijp0cnVlfQ.")  #58 (line in Coconut source)



def test_decode():  #62 (line in Coconut source)
    _coconut_match_to_0 = JWT.decode(ruby_token)  #63 (line in Coconut source)
    _coconut_match_check_0 = False  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_match_set_name_jwt = _coconut.unmatched  #63 (line in Coconut source)
        jwt = _coconut.unmatched  #63 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #63 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #63 (line in Coconut source)
            _coconut_match_set_name_jwt = _coconut_match_temp_0[0]  #63 (line in Coconut source)
            _coconut_match_check_0 = True  #63 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #63 (line in Coconut source)
            _coconut_match_check_0 = None  #63 (line in Coconut source)
            _coconut_match_left_out_0 = (_coconut_match_to_0, Just, 'Just', 1, ())  #63 (line in Coconut source)
    if _coconut_match_check_0:  #63 (line in Coconut source)
        jwt = _coconut_match_set_name_jwt  #63 (line in Coconut source)
    if not _coconut_match_check_0:  #63 (line in Coconut source)
        raise _coconut_MatchError('Just(jwt) = JWT.decode(ruby_token)', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #63 (line in Coconut source)

    assert JWT.header(jwt) == JOSEHeader(typ=Just("JWT"), alg=Just(HS256()))  #64 (line in Coconut source)
    assert (  #65 (line in Coconut source)
        show(jwt.header)  #66 (line in Coconut source)
        == 'JOSEHeader {typ = Just "JWT", cty = Nothing, alg = Just HS256, kid = Nothing}')  #67 (line in Coconut source)
    assert JWT.claims(jwt) == JWTClaimsSet(  #69 (line in Coconut source)
        unregisteredClaims=ClaimsMap({"some": String("payload")}))  #70 (line in Coconut source)
    assert JWT.signature(jwt) == nothing  #72 (line in Coconut source)



def test_verify():  #75 (line in Coconut source)
    _coconut_match_to_1 = JWT.decodeAndVerifySignature(secret, ruby_token)  #76 (line in Coconut source)
    _coconut_match_check_1 = False  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_match_set_name_jwt = _coconut.unmatched  #76 (line in Coconut source)
        jwt = _coconut.unmatched  #76 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #76 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
            _coconut_match_set_name_jwt = _coconut_match_temp_1[0]  #76 (line in Coconut source)
            _coconut_match_check_1 = True  #76 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #76 (line in Coconut source)
            _coconut_match_check_1 = None  #76 (line in Coconut source)
            _coconut_match_left_out_1 = (_coconut_match_to_1, Just, 'Just', 1, ())  #76 (line in Coconut source)
    if _coconut_match_check_1:  #76 (line in Coconut source)
        jwt = _coconut_match_set_name_jwt  #76 (line in Coconut source)
    if not _coconut_match_check_1:  #76 (line in Coconut source)
        raise _coconut_MatchError('Just(jwt) = JWT.decodeAndVerifySignature(secret, ruby_token)', _coconut_match_to_1, (), not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #76 (line in Coconut source)

    assert JWT.signature(jwt) == Just(  #77 (line in Coconut source)
        Signature("Joh1R2dYzkRvDkqv3sygm5YyK8Gi4ShZqbhK2gxcs2U"))  #78 (line in Coconut source)
    assert JWT.verify(secret, fromJust(JWT.decode(ruby_token))) == Just(jwt)  #80 (line in Coconut source)
    wrong = toVerify(hmacSecret("secret2"))  #81 (line in Coconut source)
    assert JWT.decodeAndVerifySignature(wrong, ruby_token) == nothing  #82 (line in Coconut source)
    assert JWT.decodeAndVerifySignature(secret, ruby_token[:-1] + "u") == nothing  #83 (line in Coconut source)
    assert (  #84 (line in Coconut source)
        JWT.decodeAndVerifySignature(  #85 (line in Coconut source)
            secret,  #86 (line in Coconut source)
            "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzb21lIjoicGF5bG9hZCIK." + jwt.sig.text)  #87 (line in Coconut source)
        == nothing)  #89 (line in Coconut source)



def test_no_algorithm():  #93 (line in Coconut source)
    # it must be impossible for a token that says "none" to be believed
    token = "eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJpc3MiOiJodHRwczovL2p3dC1pZHAuZXhhbXBsZS5jb20iLCJzdWIiOiJtYWlsdG86bWlrZUBleGFtcGxlLmNvbSIsIm5iZiI6MTQyNTk4MDc1NSwiZXhwIjoxNDI1OTg0MzU1LCJpYXQiOjE0MjU5ODA3NTUsImp0aSI6ImlkMTIzNDU2IiwidHlwIjoiaHR0cHM6Ly9leGFtcGxlLmNvbS9yZWdpc3RlciJ9."  #95 (line in Coconut source)
    assert JWT.decode(token) == nothing == JWT.decodeAndVerifySignature(secret, token)  #96 (line in Coconut source)
    unsigned = JWT.encodeUnsigned(JWTClaimsSet(), JOSEHeader())  #97 (line in Coconut source)
    assert isJust(JWT.decode(unsigned))  #98 (line in Coconut source)
    assert JWT.decodeAndVerifySignature(secret, unsigned) == nothing  #99 (line in Coconut source)



def test_invalid():  #102 (line in Coconut source)
    bad = [  #103 (line in Coconut source)
        "",  #104 (line in Coconut source)
        "a.",  #105 (line in Coconut source)
        "a.b",  #106 (line in Coconut source)
        "a.b.c",  #107 (line in Coconut source)
        "..",  #108 (line in Coconut source)
        "\u00e9.\u00e9.\u00e9",  #109 (line in Coconut source)
        ruby_token.replace(".", ".!")]  #110 (line in Coconut source)
    assert [JWT.decode(token) for token in bad] == [nothing,] * len(bad)  #112 (line in Coconut source)
    assert (  #113 (line in Coconut source)
        [JWT.decodeAndVerifySignature(secret, token) for token in bad]  #114 (line in Coconut source)
        == [nothing,] * len(bad))  #115 (line in Coconut source)



def test_strings_and_uris():  #119 (line in Coconut source)
    texts = [  #120 (line in Coconut source)
        "foo bar baz 2312j!@&^#^*!(*@",  #121 (line in Coconut source)
        "http://user@example.com:8900/foo/bar?baz=t;",  #122 (line in Coconut source)
        "",  #123 (line in Coconut source)
        "a:b",  #124 (line in Coconut source)
        "x: y"]  #125 (line in Coconut source)
    assert [show(fromJust(stringOrURI(s))) for s in texts] == texts  #127 (line in Coconut source)
    assert [JWT.stringOrURIToText(fromJust(stringOrURI(s))) for s in texts] == texts  #128 (line in Coconut source)



def test_dates():  #131 (line in Coconut source)
    assert fromJust(numericDate(1231231231)) < fromJust(numericDate(1231232231))  #132 (line in Coconut source)
    assert numericDate(-1) == nothing  #133 (line in Coconut source)
    exact = secondsToNominalDiffTime(Fraction("1777605333.111222"))  #134 (line in Coconut source)
    assert JWT.secondsSinceEpoch(fromJust(numericDate(exact))) == exact  #135 (line in Coconut source)
    assert A.eitherDecode(JWT.NumericDate, b"1777605333.005") == Right(  #136 (line in Coconut source)
        JWT.NumericDate(Scientific(1777605333005, -3)))  #137 (line in Coconut source)
    assert A.eitherDecode(JWT.NumericDate, b"1777605333e9999") == Left(  #139 (line in Coconut source)
        "Error in $: NumericDate too far into future")  #140 (line in Coconut source)
    assert numericDate(unIO(getPOSIXTime)) > numericDate(1777605333)  #142 (line in Coconut source)
    assert A.encode(fromJust(numericDate(1300000000))) == b"1300000000"  #143 (line in Coconut source)



def test_claims():  #146 (line in Coconut source)
    both = JWTClaimsSet(  #147 (line in Coconut source)
        iss=stringOrURI("a"),  #148 (line in Coconut source)
        unregisteredClaims=ClaimsMap({"x": String("1"), "iss": String("no")}))  #149 (line in Coconut source)
    other = JWTClaimsSet(  #151 (line in Coconut source)
        iss=stringOrURI("b"),  #152 (line in Coconut source)
        sub=stringOrURI("c"),  #153 (line in Coconut source)
        unregisteredClaims=ClaimsMap({"x": String("2"), "a": String("3")}))  #154 (line in Coconut source)
    joined = mappend(both, other)  #156 (line in Coconut source)
    assert joined == both._replace(  #157 (line in Coconut source)
        sub=stringOrURI("c"),  #158 (line in Coconut source)
        unregisteredClaims=ClaimsMap(  #159 (line in Coconut source)
            {"x": String("1"), "iss": String("no"), "a": String("3")}))  #160 (line in Coconut source)
    # the registered claims can't be changed by the others
    assert A.encode(joined) == b'{"iss":"a","sub":"c","a":"3","x":"1"}'  #164 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        mappend(JOSEHeader(kid=Just("1")), JOSEHeader(cty=Just("JWT"), kid=Just("2")))  #166 (line in Coconut source)
        == JOSEHeader(cty=Just("JWT"), kid=Just("1")))  #167 (line in Coconut source)
    assert mappend(JWTClaimsSet.__mempty__(), both) == both  #169 (line in Coconut source)



def test_audiences():  #172 (line in Coconut source)
    one, two = fromJust(stringOrURI("one")), fromJust(stringOrURI("two"))  #173 (line in Coconut source)
    single, several = (  #174 (line in Coconut source)
        JWTClaimsSet(aud=Just(Left(one))), JWTClaimsSet(aud=Just(Right([one, two]))))  #175 (line in Coconut source)
    assert [JWT.auds(c) for c in (JWTClaimsSet(), single, several)] == [[],  #177 (line in Coconut source)
        [one,],  #179 (line in Coconut source)
        [one, two]]  #180 (line in Coconut source)
    assert (  #182 (line in Coconut source)
        A.encode(single) == b'{"aud":"one"}'  #183 (line in Coconut source)
        and A.encode(several) == b'{"aud":["one","two"]}')  #184 (line in Coconut source)
    assert ([  #186 (line in Coconut source)
            (fmap)(_coconut_base_compose(JWT.auds, (list, 0, False)), A.decode(JWTClaimsSet, A.encode(c)))  #188 (line in Coconut source)
            for c in (single, several)]  #189 (line in Coconut source)
        == [Just([one,]), Just([one, two])])  #191 (line in Coconut source)
    assert A.decode(JWTClaimsSet, b'{"aud":5}') == Just(JWTClaimsSet())  #193 (line in Coconut source)
    assert (  #194 (line in Coconut source)
        A.decode(JWTClaimsSet, b'{"aud":[5]}')  #195 (line in Coconut source)
        == nothing  #196 (line in Coconut source)
        == A.decode(JWTClaimsSet, b'{"iss":5}'))  #197 (line in Coconut source)



def test_issuer():  #201 (line in Coconut source)
    token = JWT.encodeSigned(  #202 (line in Coconut source)
        hmacSecret("k"), JOSEHeader(), JWTClaimsSet(iss=stringOrURI("Foo")))  #203 (line in Coconut source)
    assert JWT.tokenIssuer(token) == stringOrURI("Foo")  #205 (line in Coconut source)
    assert JWT.tokenIssuer(ruby_token) == nothing == JWT.tokenIssuer("a")  #206 (line in Coconut source)



def test_rsa():  #209 (line in Coconut source)
    public, private = unIO(generate(128, 3))  #210 (line in Coconut source)
    key = JWT.EncodeRSAPrivateKey(private)  #211 (line in Coconut source)
    token = JWT.encodeSigned(  #212 (line in Coconut source)
        key, JOSEHeader(kid=Just("1")), JWTClaimsSet(sub=stringOrURI("me")))  #213 (line in Coconut source)
    _coconut_match_to_2 = JWT.decodeAndVerifySignature(JWT.VerifyRSAPublicKey(public), token)  #215 (line in Coconut source)
    _coconut_match_check_2 = False  #215 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        _coconut_match_set_name_jwt = _coconut.unmatched  #215 (line in Coconut source)
        jwt = _coconut.unmatched  #215 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #215 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #215 (line in Coconut source)
            _coconut_match_set_name_jwt = _coconut_match_temp_2[0]  #215 (line in Coconut source)
            _coconut_match_check_2 = True  #215 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #215 (line in Coconut source)
            _coconut_match_check_2 = None  #215 (line in Coconut source)
            _coconut_match_left_out_2 = (_coconut_match_to_2, Just, 'Just', 1, ())  #215 (line in Coconut source)
    if _coconut_match_check_2:  #215 (line in Coconut source)
        jwt = _coconut_match_set_name_jwt  #215 (line in Coconut source)
    if not _coconut_match_check_2:  #215 (line in Coconut source)
        raise _coconut_MatchError('Just(jwt) = JWT.decodeAndVerifySignature(JWT.VerifyRSAPublicKey(public), token)', _coconut_match_to_2, (), not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #215 (line in Coconut source)

    assert jwt.header == JOSEHeader(Just("JWT"), nothing, Just(RS256()), Just("1"))  #216 (line in Coconut source)
    assert JWT.decodeAndVerifySignature(toVerify(key), token) == Just(jwt)  #217 (line in Coconut source)
    assert (  #218 (line in Coconut source)
        JWT.decodeAndVerifySignature(JWT.VerifyRSAPublicKey(public), token[:-4])  #219 (line in Coconut source)
        == nothing)  #220 (line in Coconut source)
    # the public key isn't a secret, so a signature made with it as one is no good
    forged = JWT.encodeSigned(  #223 (line in Coconut source)
        hmacSecret(str(public.public_n)), JOSEHeader(), JWTClaimsSet())  #224 (line in Coconut source)
    assert (  #226 (line in Coconut source)
        JWT.decodeAndVerifySignature(JWT.VerifyRSAPublicKey(public), forged) == nothing)  #227 (line in Coconut source)
    assert "private" not in show(key) and show(secret) == "<VerifyHMACSecret>"  #229 (line in Coconut source)



def test_no_keys():  #232 (line in Coconut source)
    assert JWT.readRsaSecret(b"") == nothing == JWT.readRsaPublicKey(b"")  #233 (line in Coconut source)



@do  #236 (line in Coconut source)
@_coconut_lazy_annotated  #237 (line in Coconut source)
async def _claims() -> Gen[JWTClaimsSet]:  #237 (line in Coconut source)
    texts = elements([  #238 (line in Coconut source)
            nothing,  #240 (line in Coconut source)
            stringOrURI("a b"),  #241 (line in Coconut source)
            stringOrURI("http://example.com/\u00e9"),  #242 (line in Coconut source)
            stringOrURI("mailto:me@example.com")])  #243 (line in Coconut source)
    dates = oneof([  #246 (line in Coconut source)
            elements([nothing,]),  #248 (line in Coconut source)
            choose((0, 10**13)).__fmap__(  #249 (line in Coconut source)
                lambda n: numericDate(secondsToNominalDiffTime(Fraction(n, 1000))))])  #250 (line in Coconut source)
    fields: T.List[T.Any] = [  #254 (line in Coconut source)
        await texts,  #255 (line in Coconut source)
        await texts,  #256 (line in Coconut source)
        await listOf(texts),  #257 (line in Coconut source)
        await dates,  #258 (line in Coconut source)
        await dates,  #259 (line in Coconut source)
        await dates,  #260 (line in Coconut source)
        await texts]  #261 (line in Coconut source)
    aud: Maybe[Either[JWT.StringOrURI, _coconut.typing.Sequence[JWT.StringOrURI]]] = Just(  #263 (line in Coconut source)
        Right([x.x for x in fields[2] if (isinstance)(x, Just)]))  #264 (line in Coconut source)
    return Gen.__pure__(  #266 (line in Coconut source)
        JWTClaimsSet(  #267 (line in Coconut source)
            fields[0], fields[1], aud, fields[3], fields[4], fields[5], fields[6], root))  #268 (line in Coconut source)



def test_round_trips():  #273 (line in Coconut source)
    key = JWT.EncodeHMACSecret(unIO(getRandomBytes(32)))  #274 (line in Coconut source)
    unIO(quickCheck(withMaxSuccess(50, forAll(_claims(), lambda claims: (  #275 (line in Coconut source)
        JWT.decodeAndVerifySignature(  #276 (line in Coconut source)
            toVerify(key), JWT.encodeSigned(key, JOSEHeader(), claims)  #277 (line in Coconut source)
        ).__fmap__(((lambda _coconut_obj: _coconut_obj.claims) if TYPE_CHECKING else _coconut.operator.attrgetter("claims")))  #278 (line in Coconut source)
        == Just(claims))))))  #279 (line in Coconut source)
