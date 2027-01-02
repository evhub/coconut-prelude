#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e6fdabd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_password.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Password.*, whose hashes are the password package's own expected ones."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import pytest  #3 (line in Coconut source)

from prelude.base.io import unIO  #5 (line in Coconut source)
from prelude.base.read import read  #6 (line in Coconut source)
from prelude.base.show import show  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Password import PBKDF2  #9 (line in Coconut source)
from prelude.Data.Password import PasswordCheck  #9 (line in Coconut source)
from prelude.Data.Password import PasswordCheckFail  #9 (line in Coconut source)
from prelude.Data.Password import PasswordCheckSuccess  #9 (line in Coconut source)
from prelude.Data.Password import PasswordHash  #9 (line in Coconut source)
from prelude.Data.Password import Salt  #9 (line in Coconut source)
from prelude.Data.Password import Scrypt  #9 (line in Coconut source)
from prelude.Data.Password import constEquals  #9 (line in Coconut source)
from prelude.Data.Password import mkPassword  #9 (line in Coconut source)
from prelude.Data.Password import unsafeShowPassword  #9 (line in Coconut source)
from prelude.Data.Password.Validate import CategoryAmountsAboveMaxLength  #21 (line in Coconut source)
from prelude.Data.Password.Validate import CharSetPredicate  #21 (line in Coconut source)
from prelude.Data.Password.Validate import Digit  #21 (line in Coconut source)
from prelude.Data.Password.Validate import InvalidCharSetPredicate  #21 (line in Coconut source)
from prelude.Data.Password.Validate import InvalidCharacters  #21 (line in Coconut source)
from prelude.Data.Password.Validate import InvalidLength  #21 (line in Coconut source)
from prelude.Data.Password.Validate import InvalidPassword  #21 (line in Coconut source)
from prelude.Data.Password.Validate import Lowercase  #21 (line in Coconut source)
from prelude.Data.Password.Validate import MaxLengthBelowZero  #21 (line in Coconut source)
from prelude.Data.Password.Validate import NotEnoughReqChars  #21 (line in Coconut source)
from prelude.Data.Password.Validate import PasswordTooLong  #21 (line in Coconut source)
from prelude.Data.Password.Validate import PasswordTooShort  #21 (line in Coconut source)
from prelude.Data.Password.Validate import Special  #21 (line in Coconut source)
from prelude.Data.Password.Validate import Uppercase  #21 (line in Coconut source)
from prelude.Data.Password.Validate import ValidPassword  #21 (line in Coconut source)
from prelude.Data.Password.Validate import ValidPasswordPolicy  #21 (line in Coconut source)
from prelude.Data.Password.Validate import categoryToPredicate  #21 (line in Coconut source)
from prelude.Data.Password.Validate import defaultCharSet  #21 (line in Coconut source)
from prelude.Data.Password.Validate import defaultPasswordPolicy  #21 (line in Coconut source)
from prelude.Data.Password.Validate import defaultPasswordPolicy_  #21 (line in Coconut source)
from prelude.Data.Password.Validate import isValidPassword  #21 (line in Coconut source)
from prelude.Data.Password.Validate import validatePassword  #21 (line in Coconut source)
from prelude.Data.Password.Validate import validatePasswordPolicy  #21 (line in Coconut source)


password = mkPassword("password")  #48 (line in Coconut source)


def test_hidden():  #51 (line in Coconut source)
    assert show(password) == str(password) == repr(password) == "**PASSWORD**"  #52 (line in Coconut source)
    assert unsafeShowPassword(password) == "password"  #53 (line in Coconut source)
    assert (  #54 (line in Coconut source)
        constEquals(b"a", b"a")  #55 (line in Coconut source)
        and not constEquals(b"a", b"b")  #56 (line in Coconut source)
        and not constEquals(b"a", b""))  #57 (line in Coconut source)
    assert PasswordHash("a") == PasswordHash("a") != PasswordHash("b")  #59 (line in Coconut source)
    assert show(PasswordHash("a")) == 'PasswordHash {unPasswordHash = "a"}'  #60 (line in Coconut source)
    assert read("PasswordCheckFail", PasswordCheck) == PasswordCheckFail()  #61 (line in Coconut source)



@pytest.mark.parametrize("params, salt, hashed", [(  #64 (line in Coconut source)
        PBKDF2.defaultParams,  #66 (line in Coconut source)
        b"somesalt42",  #67 (line in Coconut source)
        "sha512:25000:c29tZXNhbHQ0Mg==:RUT4QuEfyBnGIUR3R1jXbD+MjSTU+dNOLWX0mNtLKGI03PIjmxYSIN6USII99OMMhI3KR4o0tVJ1DH8XZaCtbA=="), (  #68 (line in Coconut source)
        PBKDF2.PBKDF2Params(pbkdf2Algorithm=PBKDF2.PBKDF2_MD5()),  #71 (line in Coconut source)
        b"somesalt42",  #72 (line in Coconut source)
        "md5:25000:c29tZXNhbHQ0Mg==:jiOmE1hpAp2eJwrJFbJPLw=="), (  #73 (line in Coconut source)
        PBKDF2.PBKDF2Params(pbkdf2OutputLength=16),  #76 (line in Coconut source)
        b"somesalt42",  #77 (line in Coconut source)
        "sha512:25000:c29tZXNhbHQ0Mg==:RUT4QuEfyBnGIUR3R1jXbA=="), (  #78 (line in Coconut source)
        PBKDF2.PBKDF2Params(pbkdf2Iterations=1000),  #81 (line in Coconut source)
        b"somesalt42",  #82 (line in Coconut source)
        "sha512:1000:c29tZXNhbHQ0Mg==:1gWOWLAgx5ojc3rh9uegFTRyUgKYHS84GPARbqZYIyHeAZdRQzVOLaEAg00JxeglImCAYZbBZ/dBh0Al8q1d8Q=="), (  #83 (line in Coconut source)
        PBKDF2.defaultParams,  #86 (line in Coconut source)
        b"somesalt0",  #87 (line in Coconut source)
        "sha512:25000:c29tZXNhbHQw:SjeECOnuJvRIgLwPtL/akEzSS/+5vI4ZNRxEnZUOHnDuubUg7FcIuhnwm8a9cvuOXQrqsCZPHGgh8LNpxLEvRg==")])  #88 (line in Coconut source)
def test_pbkdf2(params, salt, hashed):  #91 (line in Coconut source)
    assert PBKDF2.hashPasswordWithSalt(params, Salt(salt), password) == PasswordHash(  #92 (line in Coconut source)
        hashed)  #93 (line in Coconut source)
    assert PBKDF2.checkPassword(password, PasswordHash(hashed)) == PasswordCheckSuccess()  #95 (line in Coconut source)
    assert (  #96 (line in Coconut source)
        PBKDF2.checkPassword(password, PasswordHash("pbkdf2:" + hashed))  #97 (line in Coconut source)
        == PasswordCheckSuccess())  #98 (line in Coconut source)
    assert (  #100 (line in Coconut source)
        PBKDF2.checkPassword(mkPassword("Password"), PasswordHash(hashed))  #101 (line in Coconut source)
        == PasswordCheckFail())  #102 (line in Coconut source)



@pytest.mark.parametrize("params, salt, hashed", [(  #106 (line in Coconut source)
        Scrypt.defaultParams,  #108 (line in Coconut source)
        b"somesalt42",  #109 (line in Coconut source)
        "14|8|1|c29tZXNhbHQ0Mg==|byRql1IUuO27GSmCJ0a6ce18VJ6DwIdEcVNvvdEDFBFXosA4Vqh3SES/rR0+pY6ntCTWq4GZlQGTY67TWvWI1A=="), (  #110 (line in Coconut source)
        Scrypt.defaultParams,  #113 (line in Coconut source)
        b"somesalt0",  #114 (line in Coconut source)
        "14|8|1|c29tZXNhbHQw|us1zh+3aNbwanYjy6Ig+Ft8yAv741HCMOemJpSEP2OJSic/hwr75xCeGVGqU9yG5NUnDAZ1arPuwBkVRgdLemA=="), (  #115 (line in Coconut source)
        Scrypt.ScryptParams(scryptOutputLength=16),  #118 (line in Coconut source)
        b"somesalt42",  #119 (line in Coconut source)
        "14|8|1|c29tZXNhbHQ0Mg==|byRql1IUuO27GSmCJ0a6cQ=="), (  #120 (line in Coconut source)
        Scrypt.ScryptParams(scryptRounds=8),  #123 (line in Coconut source)
        b"somesalt42",  #124 (line in Coconut source)
        "8|8|1|c29tZXNhbHQ0Mg==|XgnxMJ3Ecu5nfvZUyHX7sCxRWRwmeyXeRpqwMy1jCGyPZCYJdGaS0fSJbenFgRoWTFqRWaJ1SoxnpWIiUIyrPw==")])  #125 (line in Coconut source)
def test_scrypt(params, salt, hashed):  #128 (line in Coconut source)
    assert Scrypt.hashPasswordWithSalt(params, Salt(salt), password) == PasswordHash(  #129 (line in Coconut source)
        hashed)  #130 (line in Coconut source)
    assert Scrypt.checkPassword(password, PasswordHash(hashed)) == PasswordCheckSuccess()  #132 (line in Coconut source)
    assert (  #133 (line in Coconut source)
        Scrypt.checkPassword(mkPassword("Password"), PasswordHash(hashed))  #134 (line in Coconut source)
        == PasswordCheckFail())  #135 (line in Coconut source)



def test_hashing():  #139 (line in Coconut source)
    params = Scrypt.ScryptParams(scryptSalt=24, scryptRounds=4)  #140 (line in Coconut source)
    hashed = unIO(Scrypt.hashPasswordWithParams(params, password))  #141 (line in Coconut source)
    assert hashed != unIO(Scrypt.hashPasswordWithParams(params, password))  #142 (line in Coconut source)
    assert Scrypt.extractParams(hashed) == Just(params)  #143 (line in Coconut source)
    assert Scrypt.checkPassword(password, hashed) == PasswordCheckSuccess()  #144 (line in Coconut source)
    other = PBKDF2.PBKDF2Params(20, PBKDF2.PBKDF2_SHA1(), 100, 64)  #145 (line in Coconut source)
    hashed_too = unIO(PBKDF2.hashPasswordWithParams(other, password))  #146 (line in Coconut source)
    # (never longer than the hash)
    assert PBKDF2.extractParams(hashed_too) == Just(  #148 (line in Coconut source)
        other._replace(pbkdf2OutputLength=20))  #149 (line in Coconut source)
    assert PBKDF2.checkPassword(password, hashed_too) == PasswordCheckSuccess()  #151 (line in Coconut source)
    assert PBKDF2.extractParams(unIO(PBKDF2.hashPassword(password))) == Just(  #152 (line in Coconut source)
        PBKDF2.defaultParams)  #153 (line in Coconut source)
    assert len(unIO(Scrypt.newSalt()).getSalt) == 32  #155 (line in Coconut source)
    assert len(unIO(PBKDF2.newSalt()).getSalt) == 16  #156 (line in Coconut source)



def test_not_hashes():  #159 (line in Coconut source)
    bad = [  #160 (line in Coconut source)
        "",  #161 (line in Coconut source)
        "14|8|1|a",  #162 (line in Coconut source)
        "x|8|1|YQ==|YQ==",  #163 (line in Coconut source)
        "-4|8|1|YQ==|YQ==",  #164 (line in Coconut source)
        "4|8|1|YQ==|!",  #165 (line in Coconut source)
        "sha3:1:YQ==:YQ==",  #166 (line in Coconut source)
        "sha1:0:YQ==:YQ==",  #167 (line in Coconut source)
        "sha1:1:YQ==:",  #168 (line in Coconut source)
        "pbkdf2:"]  #169 (line in Coconut source)
    assert {Scrypt.checkPassword(password, PasswordHash(b)) for b in bad} == {  #171 (line in Coconut source)
        PasswordCheckFail()}  #172 (line in Coconut source)
    assert {PBKDF2.checkPassword(password, PasswordHash(b)) for b in bad} == {  #174 (line in Coconut source)
        PasswordCheckFail()}  #175 (line in Coconut source)
    assert {Scrypt.extractParams(PasswordHash(b)) for b in bad} == {nothing}  #177 (line in Coconut source)


# Validating:



def test_characters():  #183 (line in Coconut source)
    def those(category):  #184 (line in Coconut source)
        return "".join(filter(categoryToPredicate(category), defaultCharSet))  #184 (line in Coconut source)

    assert those(Uppercase()) == "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  #185 (line in Coconut source)
    assert those(Lowercase()) == "abcdefghijklmnopqrstuvwxyz"  #186 (line in Coconut source)
    assert those(Digit()) == "0123456789"  #187 (line in Coconut source)
    assert those(Special()) == " !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"  #188 (line in Coconut source)



def test_validate():  #191 (line in Coconut source)
    assert isValidPassword(defaultPasswordPolicy_, mkPassword("Abcd3fgh"))  #192 (line in Coconut source)
    policy = defaultPasswordPolicy._replace(  #193 (line in Coconut source)
        uppercaseChars=1, digitChars=2, specialChars=1)  #194 (line in Coconut source)
    _coconut_match_to_0 = validatePasswordPolicy(policy)  #196 (line in Coconut source)
    _coconut_match_check_0 = False  #196 (line in Coconut source)
    if TYPE_CHECKING:  #196 (line in Coconut source)
        _coconut_match_set_name_valid = _coconut.unmatched  #196 (line in Coconut source)
        valid = _coconut.unmatched  #196 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #196 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #196 (line in Coconut source)
            _coconut_match_set_name_valid = _coconut_match_temp_0[0]  #196 (line in Coconut source)
            _coconut_match_check_0 = True  #196 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #196 (line in Coconut source)
            _coconut_match_check_0 = None  #196 (line in Coconut source)
            _coconut_match_left_out_0 = (_coconut_match_to_0, Right, 'Right', 1, ())  #196 (line in Coconut source)
    if _coconut_match_check_0:  #196 (line in Coconut source)
        valid = _coconut_match_set_name_valid  #196 (line in Coconut source)
    if not _coconut_match_check_0:  #196 (line in Coconut source)
        raise _coconut_MatchError('Right(valid) = validatePasswordPolicy(policy)', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #196 (line in Coconut source)

    assert valid.fromValidPasswordPolicy == policy, TYPE_CHECKING or _coconut_assert_msg('valid.fromValidPasswordPolicy == policy', 'valid.fromValidPasswordPolicy', valid.fromValidPasswordPolicy, 'policy', policy)  #197 (line in Coconut source)
    assert validatePassword(valid, mkPassword("Abc-12345")) == ValidPassword()  #198 (line in Coconut source)
    assert validatePassword(valid, mkPassword("p\u00e4ss1")) == InvalidPassword([  #199 (line in Coconut source)
        PasswordTooShort(8, 5),  #200 (line in Coconut source)
        InvalidCharacters("\u00e4"),  #201 (line in Coconut source)
        NotEnoughReqChars(Uppercase(), 1, 0),  #202 (line in Coconut source)
        NotEnoughReqChars(Special(), 1, 0),  #203 (line in Coconut source)
        NotEnoughReqChars(Digit(), 2, 1)])  #204 (line in Coconut source)
    assert (  #206 (line in Coconut source)
        validatePassword(defaultPasswordPolicy_, mkPassword("x" * 65))  #207 (line in Coconut source)
        == InvalidPassword([PasswordTooLong(64, 65),]))  #208 (line in Coconut source)



def test_policies():  #212 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def reasons(**changes):  #213 (line in Coconut source)
        return _coconut_tail_call_of(validatePasswordPolicy)(  #213 (line in Coconut source)
            defaultPasswordPolicy._replace(**changes))  #214 (line in Coconut source)


    assert validatePasswordPolicy(defaultPasswordPolicy) == Right(defaultPasswordPolicy_)  #217 (line in Coconut source)
    assert reasons(maximumLength=0) == Left([MaxLengthBelowZero(0), InvalidLength(8, 0)])  #218 (line in Coconut source)
    assert reasons(minimumLength=65) == Left([InvalidLength(65, 64),])  #219 (line in Coconut source)
    assert reasons(lowercaseChars=60, digitChars=5, specialChars=-9) == Left(  #220 (line in Coconut source)
        [CategoryAmountsAboveMaxLength(64, 65),])  #221 (line in Coconut source)
    assert (  #223 (line in Coconut source)
        reasons(lowercaseChars=1, charSetPredicate=CharSetPredicate(((lambda _coconut_obj: _coconut_obj.isupper()) if TYPE_CHECKING else _coconut.operator.methodcaller("isupper"))))  #224 (line in Coconut source)
        == Left([InvalidCharSetPredicate(Lowercase(), 1),]))  #225 (line in Coconut source)



def test_policy_instances():  #229 (line in Coconut source)
    more = defaultPasswordPolicy._replace(digitChars=1)  #230 (line in Coconut source)
    assert defaultPasswordPolicy < more and more >= defaultPasswordPolicy  #231 (line in Coconut source)
    assert defaultPasswordPolicy == defaultPasswordPolicy._replace(  #232 (line in Coconut source)
        charSetPredicate=CharSetPredicate(const(True)))  #233 (line in Coconut source)
    assert ValidPasswordPolicy(defaultPasswordPolicy) < ValidPasswordPolicy(more)  #235 (line in Coconut source)
    assert (  #236 (line in Coconut source)
        show(more)  #237 (line in Coconut source)
        == "PasswordPolicy {minimumLength = 8, maximumLength = 64, uppercaseChars = 0, lowercaseChars = 0, specialChars = 0, digitChars = 1, charSetPredicate = <FUNCTION>}")  #238 (line in Coconut source)
