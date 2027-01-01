#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15a516b3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Password/PBKDF2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Password.PBKDF2 (the password package): password hashes made by PBKDF2,
for when it has to be a standard one; Scrypt is better otherwise. This module
is meant to be imported qualified.

    hashed = await PBKDF2.hashPassword(mkPassword("foobar"))
    hashed.unPasswordHash    # 'sha512:25000:<the salt>:<the hash>'
    PBKDF2.checkPassword(mkPassword("foobar"), hashed)    # PasswordCheckSuccess()

The default is the package's 25,000 iterations, which was plenty in the
2010s: today's advice for SHA512 is 210,000 or more.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import fst  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import MD5  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA1  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashDigestSize  #20 (line in Coconut source)
import prelude.Crypto.KDF.PBKDF2 as _PBKDF2  #28 (line in Coconut source)
from prelude.Data.Password.Internal import PasswordCheck  #29 (line in Coconut source)
from prelude.Data.Password.Internal import PasswordCheckFail  #29 (line in Coconut source)
from prelude.Data.Password.Internal import PasswordCheckSuccess  #29 (line in Coconut source)
from prelude.Data.Password.Internal import from64  #29 (line in Coconut source)
from prelude.Data.Password.Internal import matches  #29 (line in Coconut source)
from prelude.Data.Password.Internal import readCount  #29 (line in Coconut source)
from prelude.Data.Password.Internal import toBase64  #29 (line in Coconut source)
import prelude.Data.Password.Internal as _Internal  #38 (line in Coconut source)
from prelude.Data.Password.Types import Password  #39 (line in Coconut source)
from prelude.Data.Password.Types import PasswordHash  #39 (line in Coconut source)
from prelude.Data.Password.Types import Salt  #39 (line in Coconut source)
from prelude.Data.Password.Types import mkPassword  #39 (line in Coconut source)
from prelude.Data.Password.Types import unsafeShowPassword  #39 (line in Coconut source)


class PBKDF2():  #44 (line in Coconut source)
    """
    data PBKDF2
    -- only for types, such as PasswordHash[PBKDF2]
    """  #48 (line in Coconut source)


class _coconut_union_PBKDF2Algorithm(_coconut.union_base):  #51 (line in Coconut source)
    """
    data PBKDF2Algorithm = PBKDF2_MD5 | PBKDF2_SHA1 | PBKDF2_SHA256 | PBKDF2_SHA512
    """  #54 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PBKDF2_MD5], _coconut.typing.Type[PBKDF2_SHA1], _coconut.typing.Type[PBKDF2_SHA256], _coconut.typing.Type[PBKDF2_SHA512]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PBKDF2Algorithm]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('PBKDF2_MD5', 'PBKDF2_SHA1', 'PBKDF2_SHA256', 'PBKDF2_SHA512')  #51 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PBKDF2Algorithm = _coconut.class_named(_coconut_py_str('PBKDF2Algorithm'))(_coconut_union_PBKDF2Algorithm)  #51 (line in Coconut source)
class PBKDF2_MD5(_coconut_union_PBKDF2Algorithm, _coconut.collections.namedtuple("PBKDF2_MD5", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class PBKDF2_SHA1(_coconut_union_PBKDF2Algorithm, _coconut.collections.namedtuple("PBKDF2_SHA1", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class PBKDF2_SHA256(_coconut_union_PBKDF2Algorithm, _coconut.collections.namedtuple("PBKDF2_SHA256", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class PBKDF2_SHA512(_coconut_union_PBKDF2Algorithm, _coconut.collections.namedtuple("PBKDF2_SHA512", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)



if TYPE_CHECKING:  #51 (line in Coconut source)
    PBKDF2Algorithm: _coconut.typing.TypeAlias = PBKDF2_MD5 | PBKDF2_SHA1 | PBKDF2_SHA256 | PBKDF2_SHA512  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_PBKDF2Algorithm.__union_variants__ = (PBKDF2_MD5, PBKDF2_SHA1, PBKDF2_SHA256, PBKDF2_SHA512)  #51 (line in Coconut source)
    _coconut_union_PBKDF2Algorithm.__union__ = _coconut_union_PBKDF2Algorithm  #51 (line in Coconut source)
    PBKDF2Algorithm = _coconut_union_PBKDF2Algorithm  #51 (line in Coconut source)

_ALGORITHMS: T.Dict[str, (_coconut.typing.Tuple[PBKDF2Algorithm, HashAlgorithm])] = {  #61 (line in Coconut source)
    "md5": (PBKDF2_MD5(), MD5()),  #62 (line in Coconut source)
    "sha1": (PBKDF2_SHA1(), SHA1()),  #63 (line in Coconut source)
    "sha256": (PBKDF2_SHA256(), SHA256()),  #64 (line in Coconut source)
    "sha512": (PBKDF2_SHA512(), SHA512())}  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

_NAMES = {alg: (name, hash_) for name, (alg, hash_) in _ALGORITHMS.items()}  #68 (line in Coconut source)


class PBKDF2Params(_coconut.NamedTuple("PBKDF2Params", [("pbkdf2Salt", 'int'), ("pbkdf2Algorithm", 'PBKDF2Algorithm'), ("pbkdf2Iterations", 'int'), ("pbkdf2OutputLength", 'int')])):  #71 (line in Coconut source)
    """
    data PBKDF2Params = PBKDF2Params {
        pbkdf2Salt :: Word32, pbkdf2Algorithm :: PBKDF2Algorithm, pbkdf2Iterations :: Word32, pbkdf2OutputLength :: Word32
    }
    -- the salt and the output are in bytes; the output is never longer than the
    --  algorithm's hashes
    """  #83 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('pbkdf2Salt', 'pbkdf2Algorithm', 'pbkdf2Iterations', 'pbkdf2OutputLength')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        pbkdf2Salt: int  #71 (line in Coconut source)
        pbkdf2Algorithm: PBKDF2Algorithm  #71 (line in Coconut source)
        pbkdf2Iterations: int  #71 (line in Coconut source)
        pbkdf2OutputLength: int  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pbkdf2Salt, pbkdf2Algorithm, pbkdf2Iterations, pbkdf2OutputLength,) = _coconut.data_field_getters(4)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls,  #71 (line in Coconut source)
        pbkdf2Salt: int=16,  #72 (line in Coconut source)
        pbkdf2Algorithm: PBKDF2Algorithm=PBKDF2_SHA512(),  #73 (line in Coconut source)
        pbkdf2Iterations: int=25000,  #74 (line in Coconut source)
        pbkdf2OutputLength: int=64):  #75 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pbkdf2Salt, pbkdf2Algorithm, pbkdf2Iterations, pbkdf2OutputLength))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #71 (line in Coconut source)
        _field_defaults = {"pbkdf2Salt": __new__.__defaults__[0], "pbkdf2Algorithm": __new__.__defaults__[1], "pbkdf2Iterations": __new__.__defaults__[2], "pbkdf2OutputLength": __new__.__defaults__[3]}  #71 (line in Coconut source)
    __record_syntax__ = True  #84 (line in Coconut source)


    #: defaultParams :: PBKDF2Params
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pbkdf2Salt', 'pbkdf2Algorithm', 'pbkdf2Iterations', 'pbkdf2OutputLength'))  #84 (line in Coconut source)

defaultParams: PBKDF2Params = PBKDF2Params()  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _key(params: PBKDF2Params, salt: bytes, password: Password) -> bytes:  #91 (line in Coconut source)
    _, alg = _NAMES[params.pbkdf2Algorithm]  #92 (line in Coconut source)
    return _coconut_tail_call_of(_PBKDF2.generate)(  #93 (line in Coconut source)
        _PBKDF2.prfHMAC(alg),  #94 (line in Coconut source)
        _PBKDF2.Parameters(  #95 (line in Coconut source)
            params.pbkdf2Iterations, min(params.pbkdf2OutputLength, hashDigestSize(alg))),  #96 (line in Coconut source)
        unsafeShowPassword(password).encode(),  #98 (line in Coconut source)
        salt)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #91 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def hashPasswordWithSalt(  #103 (line in Coconut source)
    params: PBKDF2Params,  #104 (line in Coconut source)
    salt: Salt[PBKDF2],  #105 (line in Coconut source)
    password: Password  #106 (line in Coconut source)
    ) -> PasswordHash[PBKDF2]:  #107 (line in Coconut source)
    """
    hashPasswordWithSalt :: PBKDF2Params -> Salt PBKDF2 -> Password -> PasswordHash PBKDF2
    -- only for tests: a salt should be used once
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(PasswordHash)(":".join([  #112 (line in Coconut source)
        fst(_NAMES[params.pbkdf2Algorithm]),  #113 (line in Coconut source)
        str(params.pbkdf2Iterations),  #114 (line in Coconut source)
        toBase64(salt.getSalt),  #115 (line in Coconut source)
        toBase64(_key(params, salt.getSalt, password))]))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashPasswordWithSalt)  #103 (line in Coconut source)


@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def hashPasswordWithParams(  #121 (line in Coconut source)
    params: PBKDF2Params,  #122 (line in Coconut source)
    password: Password  #123 (line in Coconut source)
    ) -> IO[PasswordHash[PBKDF2]]:  #124 (line in Coconut source)
    """
    hashPasswordWithParams :: MonadIO m => PBKDF2Params -> Password -> m (PasswordHash PBKDF2)
    """  #127 (line in Coconut source)
    salt = await _Internal.newSalt(params.pbkdf2Salt)  #128 (line in Coconut source)
    return pure(hashPasswordWithSalt(params, salt, password))  #129 (line in Coconut source)



@_coconut_tco  #132 (line in Coconut source)
def hashPassword(password: Password) -> IO[PasswordHash[PBKDF2]]:  #132 (line in Coconut source)
    """
    hashPassword :: MonadIO m => Password -> m (PasswordHash PBKDF2)
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(hashPasswordWithParams)(defaultParams, password)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashPassword)  #132 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    _Parsed = _coconut.TypeAliasType("_Parsed", '(_coconut.typing.Tuple[PBKDF2Params, bytes, bytes])')  # type: _coconut.typing.TypeAlias  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    _Parsed = _coconut_type_alias('_Parsed', '(_coconut.typing.Tuple[PBKDF2Params, bytes, bytes])', _coconut.globals())  #139 (line in Coconut source)



@_coconut_tco  #142 (line in Coconut source)
def _parsed(hashed: PasswordHash[T.Any]) -> Maybe[_Parsed]:  #142 (line in Coconut source)
    """The parameters, the salt, and the hash."""  #143 (line in Coconut source)
    while True:  #142 (line in Coconut source)
        _coconut_case_match_to_0 = hashed.unPasswordHash.split(":")  #143 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #145 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #145 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #145 (line in Coconut source)
            rest = _coconut.unmatched  #145 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1) and (_coconut_case_match_to_0[0] == "pbkdf2"):  #145 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0)[1:]  #145 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0  #145 (line in Coconut source)
            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0:  #145 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #145 (line in Coconut source)
        if _coconut_case_match_check_0 and not (rest):  #145 (line in Coconut source)
            _coconut_case_match_check_0 = False  #145 (line in Coconut source)

        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #145 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["pbkdf2"] + rest\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                assert rest  #145 (line in Coconut source)
            try:  #146 (line in Coconut source)
                _coconut_tre_check_0 = _parsed is _coconut_recursive_func_0  #146 (line in Coconut source)
            except _coconut.NameError:  #146 (line in Coconut source)
                _coconut_tre_check_0 = False  #146 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #146 (line in Coconut source)
                (hashed,) = (PasswordHash(":".join(rest)),)  #146 (line in Coconut source)
                continue  #146 (line in Coconut source)
            else:  #146 (line in Coconut source)
                return _coconut_tail_call_of(_parsed)(PasswordHash(":".join(rest)))  #146 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #147 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut.unmatched  #147 (line in Coconut source)
                _coconut_match_set_name_iterations = _coconut.unmatched  #147 (line in Coconut source)
                _coconut_match_set_name_salt = _coconut.unmatched  #147 (line in Coconut source)
                _coconut_match_set_name_key = _coconut.unmatched  #147 (line in Coconut source)
                alg = _coconut.unmatched  #147 (line in Coconut source)
                iterations = _coconut.unmatched  #147 (line in Coconut source)
                salt = _coconut.unmatched  #147 (line in Coconut source)
                key = _coconut.unmatched  #147 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 4):  #147 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_case_match_to_0[0]  #147 (line in Coconut source)
                _coconut_match_set_name_iterations = _coconut_case_match_to_0[1]  #147 (line in Coconut source)
                _coconut_match_set_name_salt = _coconut_case_match_to_0[2]  #147 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_case_match_to_0[3]  #147 (line in Coconut source)
                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_0:  #147 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #147 (line in Coconut source)
                iterations = _coconut_match_set_name_iterations  #147 (line in Coconut source)
                salt = _coconut_match_set_name_salt  #147 (line in Coconut source)
                key = _coconut_match_set_name_key  #147 (line in Coconut source)
            if _coconut_case_match_check_0 and not (alg in _ALGORITHMS):  #147 (line in Coconut source)
                _coconut_case_match_check_0 = False  #147 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #147 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [alg, iterations, salt, key]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
                if TYPE_CHECKING:  #147 (line in Coconut source)
                    assert alg in _ALGORITHMS  #147 (line in Coconut source)
                _coconut_case_match_to_1 = (readCount(iterations), from64(salt), from64(key))  #148 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #149 (line in Coconut source)
                if TYPE_CHECKING:  #149 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #149 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut.unmatched  #149 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #149 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut.unmatched  #149 (line in Coconut source)
                    n = _coconut.unmatched  #149 (line in Coconut source)
                    s = _coconut.unmatched  #149 (line in Coconut source)
                    k = _coconut.unmatched  #149 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #149 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_case_match_to_1[0]  #149 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_case_match_to_1[1]  #149 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_case_match_to_1[2]  #149 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #149 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #149 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_4[0]  #149 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_5[0]  #149 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_6[0]  #149 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #149 (line in Coconut source)
                if _coconut_case_match_check_1:  #149 (line in Coconut source)
                    n = _coconut_match_set_name_n  #149 (line in Coconut source)
                    s = _coconut_match_set_name_s  #149 (line in Coconut source)
                    k = _coconut_match_set_name_k  #149 (line in Coconut source)
                if _coconut_case_match_check_1 and not (n > 0 and k):  #149 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #149 (line in Coconut source)

                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #149 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(n), Just(s), Just(k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #149 (line in Coconut source)
                    if TYPE_CHECKING:  #149 (line in Coconut source)
                        assert n > 0 and k  #149 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(  #150 (line in Coconut source)
                        (PBKDF2Params(len(s), _ALGORITHMS[alg][0], n, len(k)), s, k))  #151 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #153 (line in Coconut source)
                    return nothing  #154 (line in Coconut source)
            else:  #155 (line in Coconut source)
                return nothing  #156 (line in Coconut source)
        return None  #142 (line in Coconut source)

_coconut_recursive_func_0 = _parsed  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #142 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def checkPassword(password: Password, hashed: PasswordHash[PBKDF2]) -> PasswordCheck:  #159 (line in Coconut source)
    """
    checkPassword :: Password -> PasswordHash PBKDF2 -> PasswordCheck
    """  #162 (line in Coconut source)
    def _coconut_lambda_0(parts: _Parsed):  #164 (line in Coconut source)
        return (parts[2], (lambda: _key(parts[0], parts[1], password)))  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #163 (line in Coconut source)
        lambda: {"_Parsed": lambda: _Parsed})  #164 (line in Coconut source)



    return _coconut_tail_call_of(matches)(fmap(  #163 (line in Coconut source)
        (_coconut_lambda_0),  #164 (line in Coconut source)
        _parsed(hashed)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkPassword)  #159 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def extractParams(hashed: PasswordHash[PBKDF2]) -> Maybe[PBKDF2Params]:  #169 (line in Coconut source)
    """
    extractParams :: PasswordHash PBKDF2 -> Maybe PBKDF2Params
    -- to find out which passwords were hashed with parameters that aren't enough anymore
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), _parsed(hashed))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractParams)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def newSalt() -> IO[Salt[PBKDF2]]:  #177 (line in Coconut source)
    """
    newSalt :: MonadIO m => m (Salt PBKDF2)
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(_Internal.newSalt)(16)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newSalt)  #177 (line in Coconut source)


__all__ = [  #184 (line in Coconut source)
    "PasswordCheck",  #185 (line in Coconut source)
    "PasswordCheckFail",  #186 (line in Coconut source)
    "PasswordCheckSuccess",  #187 (line in Coconut source)
    "Password",  #188 (line in Coconut source)
    "PasswordHash",  #189 (line in Coconut source)
    "Salt",  #190 (line in Coconut source)
    "mkPassword",  #191 (line in Coconut source)
    "unsafeShowPassword",  #192 (line in Coconut source)
    "PBKDF2",  #193 (line in Coconut source)
    "PBKDF2Algorithm",  #194 (line in Coconut source)
    "PBKDF2_MD5",  #195 (line in Coconut source)
    "PBKDF2_SHA1",  #196 (line in Coconut source)
    "PBKDF2_SHA256",  #197 (line in Coconut source)
    "PBKDF2_SHA512",  #198 (line in Coconut source)
    "PBKDF2Params",  #199 (line in Coconut source)
    "defaultParams",  #200 (line in Coconut source)
    "hashPasswordWithSalt",  #201 (line in Coconut source)
    "hashPasswordWithParams",  #202 (line in Coconut source)
    "hashPassword",  #203 (line in Coconut source)
    "checkPassword",  #204 (line in Coconut source)
    "extractParams",  #205 (line in Coconut source)
    "newSalt"]  #206 (line in Coconut source)
