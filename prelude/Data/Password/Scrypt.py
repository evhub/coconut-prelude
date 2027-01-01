#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5321d221

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Password/Scrypt.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Password.Scrypt (the password package): password hashes made by scrypt,
which takes a lot of memory as well as time, so guessing with graphics cards
doesn't help much. This module is meant to be imported qualified.

    hashed = await Scrypt.hashPassword(mkPassword("foobar"))
    hashed.unPasswordHash    # '14|8|1|<the salt>|<the hash>'
    Scrypt.checkPassword(mkPassword("foobar"), hashed)    # PasswordCheckSuccess()
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
import prelude.Crypto.KDF.Scrypt as _Scrypt  #17 (line in Coconut source)
from prelude.Data.Password.Internal import PasswordCheck  #18 (line in Coconut source)
from prelude.Data.Password.Internal import PasswordCheckFail  #18 (line in Coconut source)
from prelude.Data.Password.Internal import PasswordCheckSuccess  #18 (line in Coconut source)
from prelude.Data.Password.Internal import from64  #18 (line in Coconut source)
from prelude.Data.Password.Internal import matches  #18 (line in Coconut source)
from prelude.Data.Password.Internal import readCount  #18 (line in Coconut source)
from prelude.Data.Password.Internal import toBase64  #18 (line in Coconut source)
import prelude.Data.Password.Internal as _Internal  #27 (line in Coconut source)
from prelude.Data.Password.Types import Password  #28 (line in Coconut source)
from prelude.Data.Password.Types import PasswordHash  #28 (line in Coconut source)
from prelude.Data.Password.Types import Salt  #28 (line in Coconut source)
from prelude.Data.Password.Types import mkPassword  #28 (line in Coconut source)
from prelude.Data.Password.Types import unsafeShowPassword  #28 (line in Coconut source)


class Scrypt():  #33 (line in Coconut source)
    """
    data Scrypt
    -- only for types, such as PasswordHash[Scrypt]
    """  #37 (line in Coconut source)


class ScryptParams(_coconut.NamedTuple("ScryptParams", [("scryptSalt", 'int'), ("scryptRounds", 'int'), ("scryptBlockSize", 'int'), ("scryptParallelism", 'int'), ("scryptOutputLength", 'int')])):  #40 (line in Coconut source)
    """
    data ScryptParams = ScryptParams {
        scryptSalt :: Word32, scryptRounds :: Word32, scryptBlockSize :: Word32,
        scryptParallelism :: Word32, scryptOutputLength :: Word32
    }
    -- the salt and the output are in bytes; one more round takes twice as long,
    --  and twice as much memory
    """  #54 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('scryptSalt', 'scryptRounds', 'scryptBlockSize', 'scryptParallelism', 'scryptOutputLength')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        scryptSalt: int  #40 (line in Coconut source)
        scryptRounds: int  #40 (line in Coconut source)
        scryptBlockSize: int  #40 (line in Coconut source)
        scryptParallelism: int  #40 (line in Coconut source)
        scryptOutputLength: int  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scryptSalt, scryptRounds, scryptBlockSize, scryptParallelism, scryptOutputLength,) = _coconut.data_field_getters(5)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls,  #40 (line in Coconut source)
        scryptSalt: int=32,  #41 (line in Coconut source)
        scryptRounds: int=14,  #42 (line in Coconut source)
        scryptBlockSize: int=8,  #43 (line in Coconut source)
        scryptParallelism: int=1,  #44 (line in Coconut source)
        scryptOutputLength: int=64):  #45 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (scryptSalt, scryptRounds, scryptBlockSize, scryptParallelism, scryptOutputLength))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #40 (line in Coconut source)
        _field_defaults = {"scryptSalt": __new__.__defaults__[0], "scryptRounds": __new__.__defaults__[1], "scryptBlockSize": __new__.__defaults__[2], "scryptParallelism": __new__.__defaults__[3], "scryptOutputLength": __new__.__defaults__[4]}  #40 (line in Coconut source)
    __record_syntax__ = True  #55 (line in Coconut source)


    #: defaultParams :: ScryptParams
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scryptSalt', 'scryptRounds', 'scryptBlockSize', 'scryptParallelism', 'scryptOutputLength'))  #55 (line in Coconut source)

defaultParams: ScryptParams = ScryptParams()  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _key(  #62 (line in Coconut source)
    params: ScryptParams,  #63 (line in Coconut source)
    salt: bytes,  #64 (line in Coconut source)
    password: Password  #65 (line in Coconut source)
    ) -> bytes:  #66 (line in Coconut source)
    return _coconut_tail_call_of(_Scrypt.generate)(  #66 (line in Coconut source)
        _Scrypt.Parameters(  #67 (line in Coconut source)
            2**params.scryptRounds,  #68 (line in Coconut source)
            params.scryptBlockSize,  #69 (line in Coconut source)
            params.scryptParallelism,  #70 (line in Coconut source)
            params.scryptOutputLength),  #71 (line in Coconut source)
        unsafeShowPassword(password).encode(),  #73 (line in Coconut source)
        salt)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #62 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def hashPasswordWithSalt(  #78 (line in Coconut source)
    params: ScryptParams,  #79 (line in Coconut source)
    salt: Salt[Scrypt],  #80 (line in Coconut source)
    password: Password  #81 (line in Coconut source)
    ) -> PasswordHash[Scrypt]:  #82 (line in Coconut source)
    """
    hashPasswordWithSalt :: ScryptParams -> Salt Scrypt -> Password -> PasswordHash Scrypt
    -- only for tests: a salt should be used once
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(PasswordHash)("|".join([  #87 (line in Coconut source)
        str(params.scryptRounds),  #88 (line in Coconut source)
        str(params.scryptBlockSize),  #89 (line in Coconut source)
        str(params.scryptParallelism),  #90 (line in Coconut source)
        toBase64(salt.getSalt),  #91 (line in Coconut source)
        toBase64(_key(params, salt.getSalt, password))]))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashPasswordWithSalt)  #78 (line in Coconut source)


@do  #96 (line in Coconut source)
@_coconut_lazy_annotated  #97 (line in Coconut source)
async def hashPasswordWithParams(  #97 (line in Coconut source)
    params: ScryptParams,  #98 (line in Coconut source)
    password: Password  #99 (line in Coconut source)
    ) -> IO[PasswordHash[Scrypt]]:  #100 (line in Coconut source)
    """
    hashPasswordWithParams :: MonadIO m => ScryptParams -> Password -> m (PasswordHash Scrypt)
    """  #103 (line in Coconut source)
    salt = await _Internal.newSalt(params.scryptSalt)  #104 (line in Coconut source)
    return pure(hashPasswordWithSalt(params, salt, password))  #105 (line in Coconut source)



@_coconut_tco  #108 (line in Coconut source)
def hashPassword(password: Password) -> IO[PasswordHash[Scrypt]]:  #108 (line in Coconut source)
    """
    hashPassword :: MonadIO m => Password -> m (PasswordHash Scrypt)
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(hashPasswordWithParams)(defaultParams, password)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashPassword)  #108 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    _Parsed = _coconut.TypeAliasType("_Parsed", '(_coconut.typing.Tuple[ScryptParams, bytes, bytes])')  # type: _coconut.typing.TypeAlias  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    _Parsed = _coconut_type_alias('_Parsed', '(_coconut.typing.Tuple[ScryptParams, bytes, bytes])', _coconut.globals())  #115 (line in Coconut source)



@_coconut_tco  #118 (line in Coconut source)
def _parsed(hashed: PasswordHash[T.Any]) -> Maybe[_Parsed]:  #118 (line in Coconut source)
    """The parameters, the salt, and the hash."""  #119 (line in Coconut source)
    _coconut_case_match_to_0 = hashed.unPasswordHash.split("|")  #120 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #121 (line in Coconut source)
        _coconut_match_set_name_rounds = _coconut.unmatched  #121 (line in Coconut source)
        _coconut_match_set_name_size = _coconut.unmatched  #121 (line in Coconut source)
        _coconut_match_set_name_parallelism = _coconut.unmatched  #121 (line in Coconut source)
        _coconut_match_set_name_salt = _coconut.unmatched  #121 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #121 (line in Coconut source)
        rounds = _coconut.unmatched  #121 (line in Coconut source)
        size = _coconut.unmatched  #121 (line in Coconut source)
        parallelism = _coconut.unmatched  #121 (line in Coconut source)
        salt = _coconut.unmatched  #121 (line in Coconut source)
        key = _coconut.unmatched  #121 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 5):  #121 (line in Coconut source)
        _coconut_match_set_name_rounds = _coconut_case_match_to_0[0]  #121 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_case_match_to_0[1]  #121 (line in Coconut source)
        _coconut_match_set_name_parallelism = _coconut_case_match_to_0[2]  #121 (line in Coconut source)
        _coconut_match_set_name_salt = _coconut_case_match_to_0[3]  #121 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_case_match_to_0[4]  #121 (line in Coconut source)
        _coconut_case_match_check_0 = True  #121 (line in Coconut source)
    if _coconut_case_match_check_0:  #121 (line in Coconut source)
        rounds = _coconut_match_set_name_rounds  #121 (line in Coconut source)
        size = _coconut_match_set_name_size  #121 (line in Coconut source)
        parallelism = _coconut_match_set_name_parallelism  #121 (line in Coconut source)
        salt = _coconut_match_set_name_salt  #121 (line in Coconut source)
        key = _coconut_match_set_name_key  #121 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #121 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [rounds, size, parallelism, salt, key]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
        numbers = [readCount(rounds), readCount(size), readCount(parallelism)]  #122 (line in Coconut source)
        _coconut_case_match_to_1 = (*numbers, from64(salt), from64(key))  #123 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #124 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #124 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #124 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #124 (line in Coconut source)
            _coconut_match_set_name_s = _coconut.unmatched  #124 (line in Coconut source)
            _coconut_match_set_name_k = _coconut.unmatched  #124 (line in Coconut source)
            n = _coconut.unmatched  #124 (line in Coconut source)
            r = _coconut.unmatched  #124 (line in Coconut source)
            p = _coconut.unmatched  #124 (line in Coconut source)
            s = _coconut.unmatched  #124 (line in Coconut source)
            k = _coconut.unmatched  #124 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 5):  #124 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_1[0]  #124 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_1[1]  #124 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_1[2]  #124 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_1[3]  #124 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_1[4]  #124 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #124 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #124 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_5[0]  #124 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_6[0]  #124 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_7[0]  #124 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_8[0]  #124 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_9[0]  #124 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_1:  #124 (line in Coconut source)
            n = _coconut_match_set_name_n  #124 (line in Coconut source)
            r = _coconut_match_set_name_r  #124 (line in Coconut source)
            p = _coconut_match_set_name_p  #124 (line in Coconut source)
            s = _coconut_match_set_name_s  #124 (line in Coconut source)
            k = _coconut_match_set_name_k  #124 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #124 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(n), Just(r), Just(p), Just(s), Just(k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #124 (line in Coconut source)
            return _coconut_tail_call_of(Just)((ScryptParams(len(s), n, r, p, len(k)), s, k))  #125 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #126 (line in Coconut source)
            return nothing  #127 (line in Coconut source)
    else:  #128 (line in Coconut source)
        return nothing  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #118 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def checkPassword(password: Password, hashed: PasswordHash[Scrypt]) -> PasswordCheck:  #132 (line in Coconut source)
    """
    checkPassword :: Password -> PasswordHash Scrypt -> PasswordCheck
    """  #135 (line in Coconut source)
    def _coconut_lambda_0(parts: _Parsed):  #137 (line in Coconut source)
        return (parts[2], (lambda: _key(parts[0], parts[1], password)))  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #136 (line in Coconut source)
        lambda: {"_Parsed": lambda: _Parsed})  #137 (line in Coconut source)



    return _coconut_tail_call_of(matches)(fmap(  #136 (line in Coconut source)
        (_coconut_lambda_0),  #137 (line in Coconut source)
        _parsed(hashed)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkPassword)  #132 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def extractParams(hashed: PasswordHash[Scrypt]) -> Maybe[ScryptParams]:  #142 (line in Coconut source)
    """
    extractParams :: PasswordHash Scrypt -> Maybe ScryptParams
    -- to find out which passwords were hashed with parameters that aren't enough anymore
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), _parsed(hashed))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractParams)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def newSalt() -> IO[Salt[Scrypt]]:  #150 (line in Coconut source)
    """
    newSalt :: MonadIO m => m (Salt Scrypt)
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(_Internal.newSalt)(32)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newSalt)  #150 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "PasswordCheck",  #158 (line in Coconut source)
    "PasswordCheckFail",  #159 (line in Coconut source)
    "PasswordCheckSuccess",  #160 (line in Coconut source)
    "Password",  #161 (line in Coconut source)
    "PasswordHash",  #162 (line in Coconut source)
    "Salt",  #163 (line in Coconut source)
    "mkPassword",  #164 (line in Coconut source)
    "unsafeShowPassword",  #165 (line in Coconut source)
    "Scrypt",  #166 (line in Coconut source)
    "ScryptParams",  #167 (line in Coconut source)
    "defaultParams",  #168 (line in Coconut source)
    "hashPasswordWithSalt",  #169 (line in Coconut source)
    "hashPasswordWithParams",  #170 (line in Coconut source)
    "hashPassword",  #171 (line in Coconut source)
    "checkPassword",  #172 (line in Coconut source)
    "extractParams",  #173 (line in Coconut source)
    "newSalt"]  #174 (line in Coconut source)
