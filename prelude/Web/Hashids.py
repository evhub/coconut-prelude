#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9f8cb90

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/Web/Hashids.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.Hashids (the hashids package): short texts that stand for lists of numbers,
which can be turned back into them by whoever knows the salt.

    context = hashidsSimple(b"this is my salt")
    encodeList(context, [1, 2, 3]) == b"laHquq"
    decode(context, b"laHquq") == [1, 2, 3]

They're the same as those that the other languages' Hashids make. This hides how
many of something there are from a glance, but isn't encryption. Sqids, in
prelude.Web.Sqids, are what its authors made to replace it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import math  #14 (line in Coconut source)
import re  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.types import error  #18 (line in Coconut source)


class HashidsContext(_coconut.NamedTuple("HashidsContext", [("guards", 'bytes'), ("seps", 'bytes'), ("salt", 'bytes'), ("minHashLength", 'int'), ("alphabet", 'bytes')])):  #21 (line in Coconut source)
    """data HashidsContext -- made by createHashidsContext, hashidsSimple, or hashidsMinimum"""  #28 (line in Coconut source)


    #: version :: String
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('guards', 'seps', 'salt', 'minHashLength', 'alphabet')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        guards: bytes  #21 (line in Coconut source)
        seps: bytes  #21 (line in Coconut source)
        salt: bytes  #21 (line in Coconut source)
        minHashLength: int  #21 (line in Coconut source)
        alphabet: bytes  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (guards, seps, salt, minHashLength, alphabet,) = _coconut.data_field_getters(5)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('guards', 'seps', 'salt', 'minHashLength', 'alphabet'))  #21 (line in Coconut source)

version = "1.0.2"  #32 (line in Coconut source)

_SEPARATORS = b"cfhistuCFHISTU"  #34 (line in Coconut source)
_LEAST_ALPHABET = 16  #35 (line in Coconut source)

#: the default alphabet, whose order matters
_ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"  #38 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def createHashidsContext(salt: bytes, minLength: int, alphabet: str) -> HashidsContext:  #41 (line in Coconut source)
    """
    createHashidsContext :: ByteString -> Int -> String -> HashidsContext
    -- with at least 16 different characters, and no spaces, in the alphabet
    """  #45 (line in Coconut source)
    chars = "".join(dict.fromkeys(alphabet)).encode("latin-1")  #46 (line in Coconut source)
    if len(chars) < _LEAST_ALPHABET:  #47 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #48 (line in Coconut source)
            f"alphabet must contain at least {_LEAST_ALPHABET} unique characters")  #49 (line in Coconut source)
    if b" " in chars:  #51 (line in Coconut source)
        return _coconut_tail_call_of(error)("alphabet cannot contain spaces")  #52 (line in Coconut source)
    seps = _shuffled(bytes((c for c in _SEPARATORS if c in chars)), salt)  #53 (line in Coconut source)
    letters = bytes((c for c in chars if c not in _SEPARATORS))  #54 (line in Coconut source)
    # (there are at least 2 separators for every 7 letters)
    wanted = max(math.ceil(len(letters) / 3.5), 2)  #56 (line in Coconut source)
    missing = max(wanted - len(seps), 0)  #57 (line in Coconut source)
    enough = seps + letters[:missing]  #58 (line in Coconut source)
    shuffled = _shuffled(letters[missing:], salt)  #59 (line in Coconut source)
    guards = math.ceil(len(shuffled) / 12)  #60 (line in Coconut source)
    return (  #61 (line in Coconut source)
        HashidsContext(enough[:guards], enough[guards:], salt, minLength, shuffled)  #62 (line in Coconut source)
        if len(shuffled) < 3  #63 (line in Coconut source)
        else HashidsContext(  #64 (line in Coconut source)
            shuffled[:guards], enough, salt, minLength, shuffled[guards:]))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createHashidsContext)  #41 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def hashidsSimple(salt: bytes) -> HashidsContext:  #70 (line in Coconut source)
    """hashidsSimple :: ByteString -> HashidsContext"""  #71 (line in Coconut source)
    return _coconut_tail_call_of(hashidsMinimum)(salt, 0)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashidsSimple)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def hashidsMinimum(salt: bytes, minLength: int) -> HashidsContext:  #75 (line in Coconut source)
    """hashidsMinimum :: ByteString -> Int -> HashidsContext -- for hashes of at least that length"""  #76 (line in Coconut source)
    return _coconut_tail_call_of(createHashidsContext)(salt, minLength, _ALPHABET)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashidsMinimum)  #75 (line in Coconut source)


def _shuffled(chars: bytes, salt: bytes) -> bytes:  #80 (line in Coconut source)
    """The characters in another order, which depends only on the salt."""  #81 (line in Coconut source)
    if not salt:  #82 (line in Coconut source)
        return chars  #83 (line in Coconut source)
    rounds = enumerate(range(len(chars) - 1, 0, -1))  #84 (line in Coconut source)

    def swap(state: (_coconut.typing.Tuple[int, bytes]), at: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, bytes]):  #86 (line in Coconut source)
        total, order = state  #87 (line in Coconut source)
        turn, i = at  #88 (line in Coconut source)
        v = turn % len(salt)  #89 (line in Coconut source)
        so_far = total + salt[v]  #90 (line in Coconut source)
        j = (salt[v] + v + so_far) % i  #91 (line in Coconut source)
        return (  #92 (line in Coconut source)
            so_far,  #93 (line in Coconut source)
            order[:j] + order[i:i + 1] + order[j + 1:i] + order[j:j + 1] + order[  #94 (line in Coconut source)
                i + 1:])  #95 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "bytes": lambda: bytes})  #86 (line in Coconut source)


    return reduce(swap, rounds, (0, chars))[1]  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffled)  #80 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def _digits(n: int, alphabet: bytes, so_far: bytes=_coconut.typing.cast(_coconut.typing.Any, ...)) -> bytes:  #102 (line in Coconut source)
        """A number in base len(alphabet), with its characters as digits."""  #102 (line in Coconut source)

        if n < len(alphabet):  #105 (line in Coconut source)
            return alphabet[n:n + 1] + so_far  #105 (line in Coconut source)
        return _digits(  #106 (line in Coconut source)
            n // len(alphabet), alphabet, alphabet[n % len(alphabet):][:1] + so_far)  #107 (line in Coconut source)


else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('0 n, alphabet, so_far=b""', {"n": 'int', "alphabet": 'bytes', "so_far": 'bytes', "return": 'bytes'})  #102 (line in Coconut source)
    def _digits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """A number in base len(alphabet), with its characters as digits."""  #102 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #102 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #102 (line in Coconut source)
        while True:  #102 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #102 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
            if not _coconut_match_check_0:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("alphabet" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 2 and "so_far" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #105 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("alphabet")  #105 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("so_far") if "so_far" in _coconut_match_kwargs else _coconut_sentinel  #105 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0  #105 (line in Coconut source)
                    _coconut_match_set_name_alphabet = _coconut_match_temp_1  #105 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_2 is _coconut_sentinel:  #105 (line in Coconut source)
                        _coconut_match_temp_2 = b""  #105 (line in Coconut source)
                    _coconut_match_set_name_so_far = _coconut_match_temp_2  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    n = _coconut_match_set_name_n  #105 (line in Coconut source)
                    alphabet = _coconut_match_set_name_alphabet  #105 (line in Coconut source)
                    so_far = _coconut_match_set_name_so_far  #105 (line in Coconut source)
                    if n < len(alphabet):  #105 (line in Coconut source)

                        return alphabet[n:n + 1] + so_far  #105 (line in Coconut source)
                    else:  #105 (line in Coconut source)
                        _coconut_match_check_0 = False  #105 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("alphabet" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 2 and "so_far" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #106 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("alphabet")  #106 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("so_far") if "so_far" in _coconut_match_kwargs else _coconut_sentinel  #106 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3  #106 (line in Coconut source)
                    _coconut_match_set_name_alphabet = _coconut_match_temp_4  #106 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_sentinel:  #106 (line in Coconut source)
                        _coconut_match_temp_5 = b""  #106 (line in Coconut source)
                    _coconut_match_set_name_so_far = _coconut_match_temp_5  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    n = _coconut_match_set_name_n  #106 (line in Coconut source)
                    alphabet = _coconut_match_set_name_alphabet  #106 (line in Coconut source)
                    so_far = _coconut_match_set_name_so_far  #106 (line in Coconut source)

                    try:  #106 (line in Coconut source)
                        _coconut_tre_check_0 = _digits is _coconut_recursive_func_0  #106 (line in Coconut source)
                    except _coconut.NameError:  #106 (line in Coconut source)
                        _coconut_tre_check_0 = False  #106 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #106 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #106 (line in Coconut source)
                            n // len(alphabet), alphabet, alphabet[n % len(alphabet):][:1] + so_far)  #107 (line in Coconut source)
                        continue  #106 (line in Coconut source)
                    else:  #106 (line in Coconut source)
                        return _coconut_tail_call_of(_digits)(  #106 (line in Coconut source)
                            n // len(alphabet), alphabet, alphabet[n % len(alphabet):][:1] + so_far)  #107 (line in Coconut source)




            if _coconut_match_check_0 is False:  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _digits', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            return None  #102 (line in Coconut source)

    _coconut_recursive_func_0 = _digits  #102 (line in Coconut source)



@_coconut_tco  #111 (line in Coconut source)
def encodeList(context: HashidsContext, numbers: _coconut.typing.Sequence[int]) -> bytes:  #111 (line in Coconut source)
    """encodeList :: HashidsContext -> [Int] -> ByteString"""  #112 (line in Coconut source)
    if not numbers:  #113 (line in Coconut source)
        return _coconut_tail_call_of(error)("encodeList: empty list")  #114 (line in Coconut source)
    if min(numbers) < 0:  #115 (line in Coconut source)
        return _coconut_tail_call_of(error)("all numbers must be non-negative")  #116 (line in Coconut source)
    guards, seps, salt, least, letters = context  #117 (line in Coconut source)
    hashed = sum((n % (100 + i) for i, n in enumerate(numbers)))  #118 (line in Coconut source)
    lottery = letters[hashed % len(letters):][:1]  #119 (line in Coconut source)

    def step(state: (_coconut.typing.Tuple[bytes, bytes]), numbered: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[bytes, bytes]):  #121 (line in Coconut source)
        text, alphabet = state  #122 (line in Coconut source)
        i, n = numbered  #123 (line in Coconut source)
        order = _shuffled(alphabet, (lottery + salt + alphabet)[:len(alphabet)])  #124 (line in Coconut source)
        digits = _digits(n, order)  #125 (line in Coconut source)
        sep = seps[n % (digits[0] + i) % len(seps):][:1]  #126 (line in Coconut source)
        return (text + digits + sep, order)  #127 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "int": lambda: int})  #121 (line in Coconut source)


    encoded, alphabet = reduce(step, enumerate(numbers), (lottery, letters))  #129 (line in Coconut source)
    text = encoded[:-1]  #130 (line in Coconut source)
    before = guards[(hashed + text[0]) % len(guards):][:1] if len(text) < least else b""  #131 (line in Coconut source)
    longer = before + text  #132 (line in Coconut source)
    after = (  #133 (line in Coconut source)
        guards[(hashed + longer[2]) % len(guards):][:1] if len(longer) < least else b"")  #134 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(longer + after, alphabet, least)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeList)  #111 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def _padded(text: bytes, alphabet: bytes, least: int) -> bytes:  #139 (line in Coconut source)
        """With halves of the alphabet around it until it's long enough."""  #139 (line in Coconut source)

        if len(text) >= least:  #142 (line in Coconut source)
            return text  #142 (line in Coconut source)
        order = _shuffled(alphabet, alphabet)  #144 (line in Coconut source)
        half = len(order) // 2  #145 (line in Coconut source)
        longer = order[half:] + text + order[:half]  #146 (line in Coconut source)
        extra = max(len(longer) - least, 0)  #147 (line in Coconut source)
        return _padded(longer[extra // 2:][:least] if extra else longer, order, least)  #148 (line in Coconut source)


else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('0 text, alphabet, least', {"text": 'bytes', "alphabet": 'bytes', "least": 'int', "return": 'bytes'})  #139 (line in Coconut source)
    def _padded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """With halves of the alphabet around it until it's long enough."""  #139 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #139 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #139 (line in Coconut source)
        while True:  #139 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #139 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #139 (line in Coconut source)
            if not _coconut_match_check_1:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("text" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("least" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[0]  #142 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("least")  #142 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_temp_6  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_1 = True  #142 (line in Coconut source)
                if _coconut_match_check_1:  #142 (line in Coconut source)
                    text = _coconut_match_set_name_text  #142 (line in Coconut source)
                    least = _coconut_match_set_name_least  #142 (line in Coconut source)
                    if len(text) >= least:  #142 (line in Coconut source)

                        return text  #142 (line in Coconut source)
                    else:  #142 (line in Coconut source)
                        _coconut_match_check_1 = False  #142 (line in Coconut source)

            if not _coconut_match_check_1:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("alphabet" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("least" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #143 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("alphabet")  #143 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("least")  #143 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_7  #143 (line in Coconut source)
                    _coconut_match_set_name_alphabet = _coconut_match_temp_8  #143 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_temp_9  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_1 = True  #143 (line in Coconut source)
                if _coconut_match_check_1:  #143 (line in Coconut source)
                    text = _coconut_match_set_name_text  #143 (line in Coconut source)
                    alphabet = _coconut_match_set_name_alphabet  #143 (line in Coconut source)
                    least = _coconut_match_set_name_least  #143 (line in Coconut source)

                    order = _shuffled(alphabet, alphabet)  #144 (line in Coconut source)
                    half = len(order) // 2  #145 (line in Coconut source)
                    longer = order[half:] + text + order[:half]  #146 (line in Coconut source)
                    extra = max(len(longer) - least, 0)  #147 (line in Coconut source)
                    try:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = _padded is _coconut_recursive_func_1  #148 (line in Coconut source)
                    except _coconut.NameError:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = False  #148 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #148 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(longer[extra // 2:][:least] if extra else longer, order, least)  #148 (line in Coconut source)
                        continue  #148 (line in Coconut source)
                    else:  #148 (line in Coconut source)
                        return _coconut_tail_call_of(_padded)(longer[extra // 2:][:least] if extra else longer, order, least)  #148 (line in Coconut source)




            if _coconut_match_check_1 is False:  #139 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _padded', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)
            return None  #139 (line in Coconut source)

    _coconut_recursive_func_1 = _padded  #139 (line in Coconut source)



@_coconut_tco  #151 (line in Coconut source)
def encode(context: HashidsContext, n: int) -> bytes:  #151 (line in Coconut source)
    """encode :: HashidsContext -> Int -> ByteString"""  #152 (line in Coconut source)
    return _coconut_tail_call_of(encodeList)(context, [n,])  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #151 (line in Coconut source)


def decode(context: HashidsContext, text: bytes) -> T.List[int]:  #156 (line in Coconut source)
    """
    decode :: HashidsContext -> ByteString -> [Int]
    -- an empty list if the text isn't one that encodeList makes
    """  #160 (line in Coconut source)
    parts = _split_on(context.guards, text)  #161 (line in Coconut source)
    main = parts[1 if len(parts) in (2, 3) else 0]  #162 (line in Coconut source)
    if not main:  #163 (line in Coconut source)
        return []  #164 (line in Coconut source)

    def step(  #166 (line in Coconut source)
        state: (_coconut.typing.Tuple[T.List[_coconut.typing.Optional[int]], bytes]),  #167 (line in Coconut source)
        digits: bytes) -> (  #168 (line in Coconut source)
        _coconut.typing.Tuple[T.List[_coconut.typing.Optional[int]], bytes]):  #169 (line in Coconut source)
        numbers, alphabet = state  #170 (line in Coconut source)
        order = _shuffled(  #171 (line in Coconut source)
            alphabet, (main[:1] + context.salt + alphabet)[:len(alphabet)])  #172 (line in Coconut source)
        return ([*numbers, _number(digits, order)], order)  #174 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "int": lambda: int, "bytes": lambda: bytes})  #166 (line in Coconut source)


    start: (_coconut.typing.Tuple[T.List[_coconut.typing.Optional[int]], bytes]) = ([], context.alphabet)  #176 (line in Coconut source)
    found = reduce(step, _split_on(context.seps, main[1:]), start)[0]  #177 (line in Coconut source)
    numbers = [n for n in found if n is not None]  #178 (line in Coconut source)
    return (  #179 (line in Coconut source)
        numbers  #180 (line in Coconut source)
        if len(numbers) == len(found) and encodeList(context, numbers) == text  #181 (line in Coconut source)
        else [])  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #156 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _split_on(chars: bytes, text: bytes) -> T.List[bytes]:  #186 (line in Coconut source)
    return _coconut_tail_call_of(re.split)(b"[" + re.escape(chars) + b"]", text)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_on)  #186 (line in Coconut source)


def _number(digits: bytes, alphabet: bytes) -> _coconut.typing.Optional[int]:  #190 (line in Coconut source)
    """What _digits was given, or None if there's something else among its digits."""  #191 (line in Coconut source)
    return None if any((c not in alphabet for c in digits)) else (  #192 (line in Coconut source)
        reduce(lambda n, c: n * len(alphabet) + alphabet.index(c), digits, 0))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def encodeHex(context: HashidsContext, text: str) -> bytes:  #197 (line in Coconut source)
    """
    encodeHex :: HashidsContext -> String -> ByteString
    -- hexadecimal digits, or nothing if there's anything else among them
    """  #201 (line in Coconut source)
    if re.fullmatch("[0-9a-fA-F]+", text):  #206 (line in Coconut source)
        return _coconut_tail_call_of(encodeList)(  #203 (line in Coconut source)
                context, [int("1" + piece, 16) for piece in re.findall(".{1,12}", text)])  #204 (line in Coconut source)
    return b""  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeHex)  #197 (line in Coconut source)


def decodeHex(context: HashidsContext, text: bytes) -> str:  #211 (line in Coconut source)
    """decodeHex :: HashidsContext -> ByteString -> String -- in lowercase"""  #212 (line in Coconut source)
    return "".join([f"{n:x}"[1:] for n in decode(context, text)])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHex)  #211 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def encodeUsingSalt(salt: bytes, n: int) -> bytes:  #216 (line in Coconut source)
    """encodeUsingSalt :: ByteString -> Int -> ByteString"""  #217 (line in Coconut source)
    return _coconut_tail_call_of(encode)(hashidsSimple(salt), n)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUsingSalt)  #216 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def encodeListUsingSalt(salt: bytes, numbers: _coconut.typing.Sequence[int]) -> bytes:  #221 (line in Coconut source)
    """encodeListUsingSalt :: ByteString -> [Int] -> ByteString"""  #222 (line in Coconut source)
    return _coconut_tail_call_of(encodeList)(hashidsSimple(salt), numbers)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeListUsingSalt)  #221 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def decodeUsingSalt(salt: bytes, text: bytes) -> T.List[int]:  #226 (line in Coconut source)
    """decodeUsingSalt :: ByteString -> ByteString -> [Int]"""  #227 (line in Coconut source)
    return _coconut_tail_call_of(decode)(hashidsSimple(salt), text)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUsingSalt)  #226 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def encodeHexUsingSalt(salt: bytes, text: str) -> bytes:  #231 (line in Coconut source)
    """encodeHexUsingSalt :: ByteString -> String -> ByteString"""  #232 (line in Coconut source)
    return _coconut_tail_call_of(encodeHex)(hashidsSimple(salt), text)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeHexUsingSalt)  #231 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def decodeHexUsingSalt(salt: bytes, text: bytes) -> str:  #236 (line in Coconut source)
    """decodeHexUsingSalt :: ByteString -> ByteString -> String"""  #237 (line in Coconut source)
    return _coconut_tail_call_of(decodeHex)(hashidsSimple(salt), text)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHexUsingSalt)  #236 (line in Coconut source)


__all__ = [  #241 (line in Coconut source)
    "HashidsContext",  #242 (line in Coconut source)
    "version",  #243 (line in Coconut source)
    "createHashidsContext",  #244 (line in Coconut source)
    "hashidsSimple",  #245 (line in Coconut source)
    "hashidsMinimum",  #246 (line in Coconut source)
    "encodeHex",  #247 (line in Coconut source)
    "decodeHex",  #248 (line in Coconut source)
    "encode",  #249 (line in Coconut source)
    "encodeList",  #250 (line in Coconut source)
    "decode",  #251 (line in Coconut source)
    "encodeUsingSalt",  #252 (line in Coconut source)
    "encodeListUsingSalt",  #253 (line in Coconut source)
    "decodeUsingSalt",  #254 (line in Coconut source)
    "encodeHexUsingSalt",  #255 (line in Coconut source)
    "decodeHexUsingSalt"]  #256 (line in Coconut source)
