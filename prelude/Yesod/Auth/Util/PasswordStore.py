#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2f84ba8

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Yesod/Auth/Util/PasswordStore.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Auth.Util.PasswordStore: passwords as what's safe to keep in a database,
with a salt, and made slowly, so that they're hard to guess from it.

    hashed = makePassword(b"hunter2", 17) |> unIO
    verifyPassword(b"hunter2", hashed) == True

Something new is better off with prelude.Data.Password, whose ways are newer;
Yesod.Auth.Email has used this one for a long time.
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



import base64 as _base64  #12 (line in Coconut source)
import hashlib as _hashlib  #13 (line in Coconut source)
import hmac as _hmac  #14 (line in Coconut source)
import os as _os  #15 (line in Coconut source)
import re as _re  #16 (line in Coconut source)

from prelude.base.deriving import Ord  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import error  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.System.Random import RandomGen  #21 (line in Coconut source)
from prelude.System.Random import uniformByteString  #21 (line in Coconut source)


@deriving(Ord)  #24 (line in Coconut source)
class Salt(_coconut.NamedTuple("Salt", [("saltBytes", 'bytes')])):  #25 (line in Coconut source)
    """
    newtype Salt = SaltBS ByteString
    -- in base 64
    """  #29 (line in Coconut source)


    #: -- makes a hash from a password, a salt, and how many times to go round
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('saltBytes',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        saltBytes: bytes  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (saltBytes,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('saltBytes',))  #25 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    Algorithm = _coconut.TypeAliasType("Algorithm", '_coconut.typing.Callable[[bytes, Salt, int], bytes]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    Algorithm = _coconut_type_alias('Algorithm', '_coconut.typing.Callable[[bytes, Salt, int], bytes]', _coconut.globals())  #33 (line in Coconut source)



@_coconut_tco  #36 (line in Coconut source)
def _sha256(s: bytes) -> bytes:  #36 (line in Coconut source)
    return _coconut_tail_call_of(_hashlib.sha256(s).digest)()  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sha256)  #36 (line in Coconut source)


def _rounds(s: bytes, n: int) -> bytes:  #39 (line in Coconut source)
    return reduce(  #39 (line in Coconut source)
        lambda found, _: _sha256(found), range(n), s)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rounds)  #39 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def pbkdf1(password: bytes, salt: Salt, n: int) -> bytes:  #44 (line in Coconut source)
    """
    pbkdf1 :: ByteString -> Salt -> Int -> ByteString
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(_rounds)(_sha256(password + salt.saltBytes), n + 1)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbkdf1)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def pbkdf2(password: bytes, salt: Salt, n: int) -> bytes:  #51 (line in Coconut source)
    """
    pbkdf2 :: ByteString -> Salt -> Int -> ByteString
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(_hashlib.pbkdf2_hmac)("sha256", password, salt.saltBytes, n)  #55 (line in Coconut source)


# Salts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbkdf2)  #51 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def makeSalt(contents: bytes) -> Salt:  #61 (line in Coconut source)
    """
    makeSalt :: ByteString -> Salt
    -- from at least 8 bytes
    """  #65 (line in Coconut source)
    if len(contents) >= 8:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Salt)(_base64.b64encode(contents))  #66 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #66 (line in Coconut source)
        "Salt too short. Minimum length is 8 characters.")  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSalt)  #61 (line in Coconut source)


def exportSalt(salt: Salt) -> bytes:  #71 (line in Coconut source)
    """
    exportSalt :: Salt -> ByteString
    """  #74 (line in Coconut source)
    return salt.saltBytes  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exportSalt)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def importSalt(salt: bytes) -> Salt:  #78 (line in Coconut source)
    """
    importSalt :: ByteString -> Salt
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(Salt)(salt)  #82 (line in Coconut source)


#: genSaltIO :: IO Salt
if not TYPE_CHECKING: _coconut_lazy_annotate_def(importSalt)  #78 (line in Coconut source)


genSaltIO: IO[Salt] = IO(lambda: makeSalt(_os.urandom(16)))  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", bound='RandomGen', infer_variance=True)  #89 (line in Coconut source)

def genSaltRandom(gen: _coconut_typevar_G_0) -> (_coconut.typing.Tuple[Salt, _coconut_typevar_G_0]):  #89 (line in Coconut source)
    """
    genSaltRandom :: RandomGen b => b -> (Salt, b)
    """  #92 (line in Coconut source)
    _coconut_where_contents_0, _coconut_where_after_0 = uniformByteString(16, gen)  #94 (line in Coconut source)


    # Hashes:


    return (makeSalt(_coconut_where_contents_0), _coconut_where_after_0)  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genSaltRandom)  #89 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    _Hash = _coconut.TypeAliasType("_Hash", '(_coconut.typing.Tuple[int, Salt, bytes])')  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _Hash = _coconut_type_alias('_Hash', '(_coconut.typing.Tuple[int, Salt, bytes])', _coconut.globals())  #100 (line in Coconut source)



@_coconut_tco  #103 (line in Coconut source)
def _read(hashed: bytes) -> Maybe[_Hash]:  #103 (line in Coconut source)
    _coconut_case_match_to_0 = hashed.split(b"|")  #104 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #105 (line in Coconut source)
        _coconut_match_set_name_strength = _coconut.unmatched  #105 (line in Coconut source)
        _coconut_match_set_name_salt = _coconut.unmatched  #105 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #105 (line in Coconut source)
        strength = _coconut.unmatched  #105 (line in Coconut source)
        salt = _coconut.unmatched  #105 (line in Coconut source)
        contents = _coconut.unmatched  #105 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 4) and (_coconut_case_match_to_0[0] == b"sha256"):  #105 (line in Coconut source)
        _coconut_match_set_name_strength = _coconut_case_match_to_0[1]  #105 (line in Coconut source)
        _coconut_match_set_name_salt = _coconut_case_match_to_0[2]  #105 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_0[3]  #105 (line in Coconut source)
        _coconut_case_match_check_0 = True  #105 (line in Coconut source)
    if _coconut_case_match_check_0:  #105 (line in Coconut source)
        strength = _coconut_match_set_name_strength  #105 (line in Coconut source)
        salt = _coconut_match_set_name_salt  #105 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #105 (line in Coconut source)
    if _coconut_case_match_check_0 and not ((  #105 (line in Coconut source)
        _re.fullmatch(br"\d+", strength) and len(contents) == 44)):  #106 (line in Coconut source)
        _coconut_case_match_check_0 = False  #105 (line in Coconut source)

    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #105 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [b"sha256", strength, salt, contents]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #105 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            assert (_re.fullmatch(br"\d+", strength) and len(contents) == 44)  #106 (line in Coconut source)
        return _coconut_tail_call_of(Just)((int(strength), Salt(salt), contents))  #107 (line in Coconut source)
    return nothing  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #103 (line in Coconut source)


def _write(strength: int, salt: Salt, contents: bytes) -> bytes:  #111 (line in Coconut source)
    return b"|".join([b"sha256", str(strength).encode(), salt.saltBytes, contents])  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #111 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def makePassword(password: bytes, strength: int) -> IO[bytes]:  #115 (line in Coconut source)
    """
    makePassword :: ByteString -> Int -> IO ByteString
    -- each strength takes twice as long as the one before it. 17 was the
    --  package's recommendation in 2015.
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(makePasswordWith)(pbkdf1, password, strength)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makePassword)  #115 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def makePasswordWith(algorithm: Algorithm, password: bytes, strength: int) -> IO[bytes]:  #124 (line in Coconut source)
    """
    makePasswordWith :: (ByteString -> Salt -> Int -> ByteString) -> ByteString -> Int -> IO ByteString
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(genSaltIO.__fmap__)(  #128 (line in Coconut source)
        lambda salt: makePasswordSaltWith(algorithm, (_coconut_left_section(_coconut.operator.pow, 2)), password, salt, strength))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makePasswordWith)  #124 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def makePasswordSalt(password: bytes, salt: Salt, strength: int) -> bytes:  #133 (line in Coconut source)
    """
    makePasswordSalt :: ByteString -> Salt -> Int -> ByteString
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(makePasswordSaltWith)(pbkdf1, (_coconut_left_section(_coconut.operator.pow, 2)), password, salt, strength)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makePasswordSalt)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def makePasswordSaltWith(  #140 (line in Coconut source)
    algorithm: Algorithm,  #141 (line in Coconut source)
    modifier: _coconut.typing.Callable[[int], int],  #142 (line in Coconut source)
    password: bytes,  #143 (line in Coconut source)
    salt: Salt,  #144 (line in Coconut source)
    strength: int  #145 (line in Coconut source)
    ) -> bytes:  #146 (line in Coconut source)
    """
    makePasswordSaltWith ::
        (ByteString -> Salt -> Int -> ByteString) -> (Int -> Int)
        -> ByteString -> Salt -> Int -> ByteString
    -- modifier says how many times to go round for a strength
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_write)(  #153 (line in Coconut source)
        strength,  #154 (line in Coconut source)
        salt,  #155 (line in Coconut source)
        _base64.b64encode(algorithm(password, salt, modifier(strength))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makePasswordSaltWith)  #140 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def verifyPassword(password: bytes, hashed: bytes) -> bool:  #160 (line in Coconut source)
    """
    verifyPassword :: ByteString -> ByteString -> Bool
    -- whether a hash was made from this password
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(verifyPasswordWith)(pbkdf1, (_coconut_left_section(_coconut.operator.pow, 2)), password, hashed)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyPassword)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def verifyPasswordWith(  #168 (line in Coconut source)
    algorithm: Algorithm,  #169 (line in Coconut source)
    modifier: _coconut.typing.Callable[[int], int],  #170 (line in Coconut source)
    password: bytes,  #171 (line in Coconut source)
    hashed: bytes  #172 (line in Coconut source)
    ) -> bool:  #173 (line in Coconut source)
    """
    verifyPasswordWith ::
        (ByteString -> Salt -> Int -> ByteString) -> (Int -> Int)
        -> ByteString -> ByteString -> Bool
    """  #178 (line in Coconut source)
    _coconut_case_match_to_1 = _read(hashed)  #179 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #180 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #180 (line in Coconut source)
        _coconut_match_set_name_strength = _coconut.unmatched  #180 (line in Coconut source)
        _coconut_match_set_name_salt = _coconut.unmatched  #180 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #180 (line in Coconut source)
        strength = _coconut.unmatched  #180 (line in Coconut source)
        salt = _coconut.unmatched  #180 (line in Coconut source)
        contents = _coconut.unmatched  #180 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #180 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #180 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #180 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3):  #180 (line in Coconut source)
                _coconut_match_set_name_strength = _coconut_match_temp_1[0]  #180 (line in Coconut source)
                _coconut_match_set_name_salt = _coconut_match_temp_1[1]  #180 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_1[2]  #180 (line in Coconut source)
                _coconut_case_match_check_1 = True  #180 (line in Coconut source)
    if _coconut_case_match_check_1:  #180 (line in Coconut source)
        strength = _coconut_match_set_name_strength  #180 (line in Coconut source)
        salt = _coconut_match_set_name_salt  #180 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #180 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #180 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((strength, salt, contents))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #180 (line in Coconut source)
        return _coconut_tail_call_of(_hmac.compare_digest)(  #180 (line in Coconut source)
            _base64.b64encode(algorithm(password, salt, modifier(strength))), contents)  #181 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #183 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #183 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #183 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #183 (line in Coconut source)
                _coconut_case_match_check_1 = True  #183 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #183 (line in Coconut source)
            return False  #183 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #179 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #179 (line in Coconut source)
                _coconut.match_already_handled()  #179 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #179 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #179 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_1))[0]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #179 (line in Coconut source)
                    _coconut.match_already_handled()  #179 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #179 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #179 (line in Coconut source)
            else:  #179 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #179 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #179 (line in Coconut source)

    raise _coconut_MatchError('match _read(hashed):', _coconut_case_match_to_1)  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyPasswordWith)  #168 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def strengthenPassword(hashed: bytes, strength: int) -> bytes:  #186 (line in Coconut source)
    """
    strengthenPassword :: ByteString -> Int -> ByteString
    -- a hash of the same password that takes longer, which can be made from the
    --  one that there is (if that's by makePassword)
    """  #191 (line in Coconut source)
    _coconut_case_match_to_2 = _read(hashed)  #192 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #193 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        _coconut_match_set_name_before = _coconut.unmatched  #193 (line in Coconut source)
        _coconut_match_set_name_salt = _coconut.unmatched  #193 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #193 (line in Coconut source)
        before = _coconut.unmatched  #193 (line in Coconut source)
        salt = _coconut.unmatched  #193 (line in Coconut source)
        contents = _coconut.unmatched  #193 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #193 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #193 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #193 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3):  #193 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_4[0]  #193 (line in Coconut source)
                _coconut_match_set_name_salt = _coconut_match_temp_4[1]  #193 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_4[2]  #193 (line in Coconut source)
                _coconut_case_match_check_2 = True  #193 (line in Coconut source)
    if _coconut_case_match_check_2:  #193 (line in Coconut source)
        before = _coconut_match_set_name_before  #193 (line in Coconut source)
        salt = _coconut_match_set_name_salt  #193 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #193 (line in Coconut source)
    if _coconut_case_match_check_2 and not (before < strength):  #193 (line in Coconut source)
        _coconut_case_match_check_2 = False  #193 (line in Coconut source)

    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #193 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((before, salt, contents))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #193 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            assert before < strength  #193 (line in Coconut source)
        return _coconut_tail_call_of(_write)(  #193 (line in Coconut source)
            strength,  #194 (line in Coconut source)
            salt,  #195 (line in Coconut source)
            _base64.b64encode(  #196 (line in Coconut source)
                _rounds(_base64.b64decode(contents), 2**strength - 2**before)))  #197 (line in Coconut source)
    return hashed  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strengthenPassword)  #186 (line in Coconut source)


def passwordStrength(hashed: bytes) -> int:  #203 (line in Coconut source)
    """
    passwordStrength :: ByteString -> Int
    -- 0 for anything that isn't a hash
    """  #207 (line in Coconut source)
    _coconut_case_match_to_3 = _read(hashed)  #208 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #209 (line in Coconut source)
    if TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #209 (line in Coconut source)
        _coconut_match_set_name_strength = _coconut.unmatched  #209 (line in Coconut source)
        strength = _coconut.unmatched  #209 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #209 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #209 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #209 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3):  #209 (line in Coconut source)
                _coconut_match_set_name_strength = _coconut_match_temp_6[0]  #209 (line in Coconut source)
                _coconut_case_match_check_3 = True  #209 (line in Coconut source)
    if _coconut_case_match_check_3:  #209 (line in Coconut source)
        strength = _coconut_match_set_name_strength  #209 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #209 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((strength, _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #209 (line in Coconut source)
        return strength  #209 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #210 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #210 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #210 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #210 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #210 (line in Coconut source)
                _coconut_case_match_check_3 = True  #210 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #210 (line in Coconut source)
            return 0  #210 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #208 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #208 (line in Coconut source)
                _coconut.match_already_handled()  #208 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #208 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #208 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_3))[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #208 (line in Coconut source)
                    _coconut.match_already_handled()  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #208 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #208 (line in Coconut source)
            else:  #208 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #208 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #208 (line in Coconut source)

    raise _coconut_MatchError('match _read(hashed):', _coconut_case_match_to_3)  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(passwordStrength)  #203 (line in Coconut source)


def isPasswordFormatValid(hashed: bytes) -> bool:  #213 (line in Coconut source)
    """
    isPasswordFormatValid :: ByteString -> Bool
    """  #216 (line in Coconut source)
    return _read(hashed) != nothing  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPasswordFormatValid)  #213 (line in Coconut source)


__all__ = [  #220 (line in Coconut source)
    "Algorithm",  #221 (line in Coconut source)
    "exportSalt",  #222 (line in Coconut source)
    "genSaltIO",  #223 (line in Coconut source)
    "genSaltRandom",  #224 (line in Coconut source)
    "importSalt",  #225 (line in Coconut source)
    "isPasswordFormatValid",  #226 (line in Coconut source)
    "makePassword",  #227 (line in Coconut source)
    "makePasswordSalt",  #228 (line in Coconut source)
    "makePasswordSaltWith",  #229 (line in Coconut source)
    "makePasswordWith",  #230 (line in Coconut source)
    "makeSalt",  #231 (line in Coconut source)
    "passwordStrength",  #232 (line in Coconut source)
    "pbkdf1",  #233 (line in Coconut source)
    "pbkdf2",  #234 (line in Coconut source)
    "Salt",  #235 (line in Coconut source)
    "strengthenPassword",  #236 (line in Coconut source)
    "verifyPassword",  #237 (line in Coconut source)
    "verifyPasswordWith"]  #238 (line in Coconut source)
