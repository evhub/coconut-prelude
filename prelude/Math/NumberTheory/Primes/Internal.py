#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ca7aba8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Primes/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What the modules of Math.NumberTheory do with plain ints: sieves, primality tests, factoring
with elliptic curves, and counting primes.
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



from bisect import bisect_left as _bisect_left  #6 (line in Coconut source)
from bisect import bisect_right as _bisect_right  #6 (line in Coconut source)
from itertools import compress as _compress  #7 (line in Coconut source)
from math import gcd as _gcd  #8 (line in Coconut source)
from math import isqrt as _isqrt  #8 (line in Coconut source)
from math import log as _log  #8 (line in Coconut source)
from math import prod as _prod  #8 (line in Coconut source)

from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Math.NumberTheory.Roots import highestPower  #11 (line in Coconut source)


# Sieves:


def _sieve(low: int, high: int, primes: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #17 (line in Coconut source)
    """The primes in range(low, high), if low is odd, given all of the odd primes up to their square root."""  #18 (line in Coconut source)
    size = (high - low + 1) // 2  #19 (line in Coconut source)
    flags = bytearray(b"\1") * size  #20 (line in Coconut source)

    def cross_out(p: int):  #22 (line in Coconut source)
        first = max(p * p, -(-low // p) * p)  #23 (line in Coconut source)
        start = (first + (0 if first % 2 else p) - low) // 2  #24 (line in Coconut source)
        flags[start::p] = bytes(len(range(start, size, p)))  # NOQA (a local array)  #25 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(cross_out, None, lambda: {"int": lambda: int})  #22 (line in Coconut source)


    (  #27 (line in Coconut source)
        (consume)(  #30 (line in Coconut source)
        (map)(cross_out, primes)))  #29 (line in Coconut source)
    return list(_compress(range(low, high, 2), flags))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sieve)  #17 (line in Coconut source)


_LIMIT = 1 << 16  #35 (line in Coconut source)

#: the primes up to _LIMIT, of which there are 6542
_coconut_where_tiny_0 = [p for p in range(3, 256, 2) if all((p % q for q in range(3, p, 2)))]  #39 (line in Coconut source)


SMALL_PRIMES: _coconut.typing.Sequence[int] = [2, *_sieve(3, _LIMIT, _coconut_where_tiny_0)]  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

def small_primes(low: int, high: int) -> _coconut.typing.Sequence[int]:  #42 (line in Coconut source)
    """The primes from low to high, for a high up to _LIMIT."""  #43 (line in Coconut source)
    return SMALL_PRIMES[_bisect_left(SMALL_PRIMES, low):_bisect_right(SMALL_PRIMES, high)]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(small_primes)  #42 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def primes_between(low: int, high: int) -> _coconut.typing.Sequence[int]:  #47 (line in Coconut source)
    """The primes from low to high."""  #48 (line in Coconut source)
    if high < _LIMIT:  #49 (line in Coconut source)
        return _coconut_tail_call_of(small_primes)(low, high)  #50 (line in Coconut source)
    if low < _LIMIT:  #51 (line in Coconut source)
        return [*small_primes(low, _LIMIT), *primes_between(_LIMIT + 1, high)]  #52 (line in Coconut source)
    root = _isqrt(high)  #53 (line in Coconut source)
    if root > max(1 << 20, 4 * (high - low)):  #54 (line in Coconut source)
        # (too far away for all of the primes that a sieve would need)
        return [n for n in range(low | 1, high + 1, 2) if is_prime(n)]  #56 (line in Coconut source)
    return _coconut_tail_call_of(_sieve)(low | 1, high + 1, primes_between(3, root))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(primes_between)  #47 (line in Coconut source)


def _offset(k: int) -> int:  #60 (line in Coconut source)
    """Where the k'th block of a list of primes starts: they get larger, up to a million or so."""  #61 (line in Coconut source)
    return (1 << k) - 1 << 10 if k <= 10 else k - 9 << 20  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #60 (line in Coconut source)


def primes_from(n: int) -> _coconut.typing.Iterable[int]:  #65 (line in Coconut source)
    """All of the primes from n on."""  #66 (line in Coconut source)
    return (  #67 (line in Coconut source)
        (flatten)(  #70 (line in Coconut source)
        (map)(lambda k: primes_between(n + _offset(k), n + _offset(k + 1) - 1),  #69 (line in Coconut source)
        count())))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(primes_from)  #65 (line in Coconut source)


def primes_down_from(n: int) -> _coconut.typing.Iterable[int]:  #74 (line in Coconut source)
    """The primes from n down to 2."""  #75 (line in Coconut source)
    return (  #76 (line in Coconut source)
        (flatten)(  #80 (line in Coconut source)
        (map)(lambda k: reversed(primes_between(n - _offset(k + 1) + 1, n - _offset(k))),  #79 (line in Coconut source)
        (takewhile)(lambda k: _offset(k) < n,  #78 (line in Coconut source)
        count()))))  #77 (line in Coconut source)


# Primality:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(primes_down_from)  #74 (line in Coconut source)


_PRIMORIAL: int = _prod(small_primes(2, 1000))  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)

#: below this, an int that's a strong pseudoprime to each of the first 13 primes is prime
#: (Sorenson and Webster, https://arxiv.org/abs/1509.00864)
_PROVED: int = 3317044064679887385961981  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


def twos(n: int) -> (_coconut.typing.Tuple[int, int]):  #93 (line in Coconut source)
    """How many times 2 divides n, and what's left of it; 0 has none."""  #94 (line in Coconut source)
    _coconut_where_k_0 = max((n & -n).bit_length() - 1, 0)  #96 (line in Coconut source)


    return (_coconut_where_k_0, n >> _coconut_where_k_0)  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(twos)  #93 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def jacobi_int(a: int, n: int, sign: int=1) -> int:  #99 (line in Coconut source)
    """The Jacobi symbol of a over an odd positive n, times sign."""  #100 (line in Coconut source)
    while True:  #99 (line in Coconut source)
        if a % n == 0:  #101 (line in Coconut source)
            return sign if n == 1 else 0  #102 (line in Coconut source)
        k, odd = twos(a % n)  #103 (line in Coconut source)
        flips = (k % 2 == 1 and n % 8 in (3, 5)) != (odd % 4 == 3 and n % 4 == 3)  #104 (line in Coconut source)
        try:  #105 (line in Coconut source)
            _coconut_tre_check_0 = jacobi_int is _coconut_recursive_func_0  #105 (line in Coconut source)
        except _coconut.NameError:  #105 (line in Coconut source)
            _coconut_tre_check_0 = False  #105 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #105 (line in Coconut source)
            (a, n, sign,) = (n, odd, -sign if flips else sign,)  #105 (line in Coconut source)
            continue  #105 (line in Coconut source)
        else:  #105 (line in Coconut source)
            return _coconut_tail_call_of(jacobi_int)(n, odd, -sign if flips else sign)  #105 (line in Coconut source)
        return None  #99 (line in Coconut source)


_coconut_recursive_func_0 = jacobi_int  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobi_int)  #99 (line in Coconut source)


def is_strong_pseudoprime(n: int, base: int) -> bool:  #108 (line in Coconut source)
    """Whether an odd n > 2 is prime or a strong Fermat pseudoprime."""  #109 (line in Coconut source)
    k, odd = twos(n - 1)  #110 (line in Coconut source)
    x = pow(base, odd, n)  #111 (line in Coconut source)
    return base % n == 0 or x == 1 or any(  #112 (line in Coconut source)
        (y == n - 1 for y in _coconut_iter_getitem(iterate(lambda y: y * y % n, x), _coconut.slice(None, k))))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_strong_pseudoprime)  #108 (line in Coconut source)


def _lucas_step(n: int, q: int, state: _coconut.typing.Sequence[int], bit: str) -> _coconut.typing.Sequence[int]:  #117 (line in Coconut source)
    """From the values of the Lucas sequences at k to those at 2*k, or at 2*k + 1 if the bit is 1."""  #118 (line in Coconut source)
    u, u1, v, qk = state  #119 (line in Coconut source)
    if bit == "0":  #120 (line in Coconut source)
        return (u * v % n, (u1 * v - qk) % n, (v * v - 2 * qk) % n, qk * qk % n)  #121 (line in Coconut source)
    return (  #122 (line in Coconut source)
        (u1 * v - qk) % n,  #123 (line in Coconut source)
        ((u1 - q * u) * v - qk) % n,  #124 (line in Coconut source)
        ((u1 - 2 * q * u) * v - qk) % n,  #125 (line in Coconut source)
        qk * qk * q % n)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lucas_step)  #117 (line in Coconut source)


def is_lucas_pseudoprime(n: int) -> bool:  #130 (line in Coconut source)
    """Whether an odd n > 2 is prime or a strong Lucas pseudoprime, with Selfridge's parameters."""  #131 (line in Coconut source)
    if _isqrt(n)**2 == n:  #132 (line in Coconut source)
        return False  #133 (line in Coconut source)
    candidates = (map)(lambda d: d if d % 4 == 1 else -d, count(5, 2))  #134 (line in Coconut source)
    d = next((d for d in candidates if jacobi_int(d, n) != 1))  #135 (line in Coconut source)
    if jacobi_int(d, n) == 0:  #136 (line in Coconut source)
        return abs(d) == n  #137 (line in Coconut source)
    k, odd = twos(n + 1)  #138 (line in Coconut source)
    q = (1 - d) // 4  #139 (line in Coconut source)
    u, _, v, qk = reduce(_coconut_partial(_lucas_step, n, q), bin(odd)[3:], (1, 1, 1, q))  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((v * v - 2 * qk) % n, qk * qk % n)) for [v, qk] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #141 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_set_name_v = _coconut.unmatched  #141 (line in Coconut source)
                _coconut_match_set_name_qk = _coconut.unmatched  #141 (line in Coconut source)
                v = _coconut.unmatched  #141 (line in Coconut source)
                qk = _coconut.unmatched  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((v, qk))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #141 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((v, qk))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_0[0]  #141 (line in Coconut source)
            _coconut_match_set_name_qk = _coconut_match_temp_0[1]  #141 (line in Coconut source)
            if _coconut_match_kwargs:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((v, qk))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            v = _coconut_match_set_name_v  #141 (line in Coconut source)
            qk = _coconut_match_set_name_qk  #141 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #141 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((v, qk))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
            return ((v * v - 2 * qk) % n, qk * qk % n)  #141 (line in Coconut source)

    doubled = iterate((((lambda _coconut_lambda_arg_0: ([(((v * v - 2 * qk) % n, qk * qk % n)) for [v, qk] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (v, qk))  #141 (line in Coconut source)
    return u == 0 or any((v == 0 for v, _ in _coconut_iter_getitem(doubled, _coconut.slice(None, k))))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_lucas_pseudoprime)  #130 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def is_probable_prime(n: int) -> bool:  #145 (line in Coconut source)
    """The Baillie-PSW test of an odd n > 2, which no composite number is known to pass."""  #146 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        return is_strong_pseudoprime(n, 2) and is_lucas_pseudoprime(n)  #147 (line in Coconut source)
    else:  #147 (line in Coconut source)
        _coconut_tail_operand_0 = is_strong_pseudoprime(n, 2)  #147 (line in Coconut source)
        if not _coconut_tail_operand_0:  #147 (line in Coconut source)
            return _coconut_tail_operand_0  #147 (line in Coconut source)
        return _coconut_tail_call_of(is_lucas_pseudoprime)(n)  #147 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_probable_prime)  #145 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def is_prime(n: int) -> bool:  #150 (line in Coconut source)
    if n < _LIMIT:  #151 (line in Coconut source)
        i = _bisect_left(SMALL_PRIMES, n)  #152 (line in Coconut source)
        return i < len(SMALL_PRIMES) and SMALL_PRIMES[i] == n  #153 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        return _gcd(n, _PRIMORIAL) == 1 and is_probable_prime(n)  #154 (line in Coconut source)
    else:  #154 (line in Coconut source)
        _coconut_tail_operand_1 = _gcd(n, _PRIMORIAL) == 1  #154 (line in Coconut source)
        if not _coconut_tail_operand_1:  #154 (line in Coconut source)
            return _coconut_tail_operand_1  #154 (line in Coconut source)
        return _coconut_tail_call_of(is_probable_prime)(n)  #154 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_prime)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def is_proved_prime(n: int) -> bool:  #157 (line in Coconut source)
    """Whether n is certainly prime."""  #158 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        return is_prime(n) and (  #159 (line in Coconut source)
            all((is_strong_pseudoprime(n, p) for p in SMALL_PRIMES[1:13]))  #160 (line in Coconut source)
            if n < _PROVED  #161 (line in Coconut source)
            else _is_pocklington(n))  #162 (line in Coconut source)
    else:  #159 (line in Coconut source)
        _coconut_tail_operand_2 = is_prime(n)  #159 (line in Coconut source)
        if not _coconut_tail_operand_2:  #161 (line in Coconut source)
            return _coconut_tail_operand_2  #161 (line in Coconut source)
        if n < _PROVED:  #161 (line in Coconut source)
            return all((is_strong_pseudoprime(n, p) for p in SMALL_PRIMES[1:13]))  #160 (line in Coconut source)
        return _coconut_tail_call_of(_is_pocklington)(n)  #162 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_proved_prime)  #157 (line in Coconut source)


def _is_pocklington(n: int) -> bool:  #166 (line in Coconut source)
    """
    Proves that n is prime from enough of the prime factors of n - 1, by Pocklington's theorem:
    each has to have a base that shows that it divides p - 1 for every prime factor p of n.
    """  #170 (line in Coconut source)

    def shows(q: int, base: int) -> _coconut.typing.Optional[bool]:  #172 (line in Coconut source)
        _coconut_where_power_0 = pow(base, (n - 1) // q, n)  #177 (line in Coconut source)

        return (False if pow(base, n - 1, n) != 1  #173 (line in Coconut source)
            else True if _gcd(_coconut_where_power_0 - 1, n) == 1  #174 (line in Coconut source)
            else None)  #175 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "bool": lambda: bool})  #172 (line in Coconut source)


    return all(  #179 (line in Coconut source)
        (is_proved_prime(q)  #180 (line in Coconut source)
        and next((shown for shown in map(_coconut_partial(shows, q), count(2)) if shown is not None))  #181 (line in Coconut source)
        for q in _enough_factors(n - 1)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_pocklington)  #166 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _enough_factors(n: int) -> _coconut.typing.Sequence[int]:  #186 (line in Coconut source)
    """Prime factors of n whose powers make up more than the square root of it."""  #187 (line in Coconut source)
    small = [p for p in SMALL_PRIMES if n % p == 0]  #188 (line in Coconut source)

    @_coconut_tco  #190 (line in Coconut source)
    def more(found: _coconut.typing.Sequence[int], known: int, rest: int) -> _coconut.typing.Sequence[int]:  #190 (line in Coconut source)
        while True:  #190 (line in Coconut source)
            if known > rest:  #191 (line in Coconut source)
                return found  #192 (line in Coconut source)
            p = rest if is_probable_prime(rest) else rough_factors(find_factor(rest))[0]  #193 (line in Coconut source)
            k, others = split_off(p, rest)  #194 (line in Coconut source)
            try:  #195 (line in Coconut source)
                _coconut_tre_check_0 = more is _coconut_recursive_func_1  #195 (line in Coconut source)
            except _coconut.NameError:  #195 (line in Coconut source)
                _coconut_tre_check_0 = False  #195 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #195 (line in Coconut source)
                (found, known, rest,) = ([*found, p], known * p**k, others,)  #195 (line in Coconut source)
                continue  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                return _coconut_tail_call_of(more)([*found, p], known * p**k, others)  #195 (line in Coconut source)
            return None  #190 (line in Coconut source)

    _coconut_recursive_func_1 = more  #190 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(more, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #190 (line in Coconut source)


    rest = reduce(lambda m, p: split_off(p, m)[1], small, n)  #197 (line in Coconut source)
    return _coconut_tail_call_of(more)(small, n // rest, rest)  #198 (line in Coconut source)


# Factoring:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enough_factors)  #186 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def split_off(p: int, n: int, k: int=0) -> (_coconut.typing.Tuple[int, int]):  #204 (line in Coconut source)
    """How many times p divides n (more than k), and what's left of it."""  #205 (line in Coconut source)
    while True:  #204 (line in Coconut source)
        q, r = divmod(n, p)  #206 (line in Coconut source)
        if r == 0 and n != 0:  #207 (line in Coconut source)
            try:  #207 (line in Coconut source)
                _coconut_tre_check_0 = split_off is _coconut_recursive_func_2  #207 (line in Coconut source)
            except _coconut.NameError:  #207 (line in Coconut source)
                _coconut_tre_check_0 = False  #207 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #207 (line in Coconut source)
                (p, n, k,) = (p, q, k + 1,)  #207 (line in Coconut source)
                continue  #207 (line in Coconut source)
            else:  #207 (line in Coconut source)
                return _coconut_tail_call_of(split_off)(p, q, k + 1)  #207 (line in Coconut source)
        return (k, n)  #207 (line in Coconut source)
        return None  #204 (line in Coconut source)






_coconut_recursive_func_2 = split_off  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split_off)  #204 (line in Coconut source)


# Points of Montgomery's elliptic curves are pairs of a projective x and z, by the modulus n; the
# curve is given by a24, which is (a + 2) / 4:
def curve_add(n: int, p0: _coconut.typing.Sequence[int], p1: _coconut.typing.Sequence[int], p2: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #214 (line in Coconut source)
    """p1 + p2, for a p0 of p1 - p2."""  #215 (line in Coconut source)
    x0, z0 = p0  #216 (line in Coconut source)
    x1, z1 = p1  #217 (line in Coconut source)
    x2, z2 = p2  #218 (line in Coconut source)
    a = (x1 - z1) * (x2 + z2)  #219 (line in Coconut source)
    b = (x1 + z1) * (x2 - z2)  #220 (line in Coconut source)
    return ((a + b)**2 % n * z0 % n, (a - b)**2 % n * x0 % n)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curve_add)  #214 (line in Coconut source)


def curve_double(n: int, a24: int, p: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #224 (line in Coconut source)
    x, z = p  #225 (line in Coconut source)
    u = (x + z)**2 % n  #226 (line in Coconut source)
    v = (x - z)**2 % n  #227 (line in Coconut source)
    t = u - v  #228 (line in Coconut source)
    return (u * v % n, (v + a24 * t) * t % n)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curve_double)  #224 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def curve_multiply(n: int, a24: int, k: int, p: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #232 (line in Coconut source)
    """p added to itself k times, with Montgomery's ladder."""  #233 (line in Coconut source)
    if k < 2:  #234 (line in Coconut source)
        return p if k else (0, 0)  #235 (line in Coconut source)

    def step(state: _coconut.typing.Sequence[_coconut.typing.Sequence[int]], bit: str) -> _coconut.typing.Sequence[_coconut.typing.Sequence[int]]:  #237 (line in Coconut source)
        p0, p1 = state  #238 (line in Coconut source)
        middle = curve_add(n, p, p0, p1)  #239 (line in Coconut source)
        return (  #240 (line in Coconut source)
            (curve_double(n, a24, p0), middle)  #241 (line in Coconut source)
            if bit == "0"  #242 (line in Coconut source)
            else (middle, curve_double(n, a24, p1)))  #243 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #237 (line in Coconut source)


    bits = bin(k)[3:]  #246 (line in Coconut source)
    p0, p1 = reduce(step, bits[:-1], (p, curve_double(n, a24, p)))  #247 (line in Coconut source)
    if k % 2:  #248 (line in Coconut source)
        return _coconut_tail_call_of(curve_add)(n, p, p0, p1)  #248 (line in Coconut source)
    return _coconut_tail_call_of(curve_double)(n, a24, p0)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curve_multiply)  #232 (line in Coconut source)


def curve_point(s: int, n: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, _coconut.typing.Sequence[int]])]:  #251 (line in Coconut source)
    """Suyama's curve (its a24) and point for s, unless there's none."""  #252 (line in Coconut source)
    u = s * s - 5  #253 (line in Coconut source)
    v = 4 * s  #254 (line in Coconut source)
    denominator = 16 * u**3 * v % n  #255 (line in Coconut source)
    if _gcd(denominator, n) != 1:  #256 (line in Coconut source)
        return None  #257 (line in Coconut source)
    a24 = (v - u)**3 * (3 * u + v) * pow(denominator, -1, n) % n  #258 (line in Coconut source)
    return None if a24 < 2 else (a24, (u**3 % n, v**3 % n))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curve_point)  #251 (line in Coconut source)


_WHEEL = 210  #262 (line in Coconut source)
_WHEEL_COPRIMES: _coconut.typing.Sequence[int] = [k for k in range(1, _WHEEL // 2) if _gcd(k, _WHEEL) == 1]  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _powers_to(bound: int) -> int:  #266 (line in Coconut source)
    """The least common multiple of everything up to the bound."""  #267 (line in Coconut source)
    return _coconut_tail_call_of(_prod)((p**int(_log(bound + 0.5, p)) for p in primes_between(2, bound)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_powers_to)  #266 (line in Coconut source)


def _try_curve(n: int, b1: int, b2: int, s: int) -> _coconut.typing.Optional[int]:  #271 (line in Coconut source)
    """
    A factor of n, if the order of the curve for s, by some prime p that divides n, has only
    factors up to b1, and maybe one more up to b2.
    """  #275 (line in Coconut source)
    curve = curve_point(s, n)  #276 (line in Coconut source)
    if curve is None:  #277 (line in Coconut source)
        return None  #278 (line in Coconut source)
    a24, start = curve  #279 (line in Coconut source)
    q = curve_multiply(n, a24, _powers_to(b1), start)  #280 (line in Coconut source)
    common = _gcd(n, q[1])  #281 (line in Coconut source)
    if common > 1:  #282 (line in Coconut source)
        return common if common < n else None  #283 (line in Coconut source)

    # every prime up to b2 is a multiple of the wheel, more or less one of the small steps
    small = [curve_multiply(n, a24, k, q) for k in _WHEEL_COPRIMES]  #286 (line in Coconut source)
    first = b1 // _WHEEL  #287 (line in Coconut source)
    step = curve_multiply(n, a24, _WHEEL, q)  #288 (line in Coconut source)
    if TYPE_CHECKING:  #289 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((p1, curve_add(n, p0, p1, step))) for [p0, p1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #290 (line in Coconut source)
    else:  #289 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #289 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_set_name_p0 = _coconut.unmatched  #289 (line in Coconut source)
                _coconut_match_set_name_p1 = _coconut.unmatched  #289 (line in Coconut source)
                p0 = _coconut.unmatched  #290 (line in Coconut source)
                p1 = _coconut.unmatched  #290 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #289 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #289 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p0, p1))', _coconut_match_args, _coconut_match_kwargs)  #289 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #289 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #289 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p0, p1))', _coconut_match_args, _coconut_match_kwargs)  #289 (line in Coconut source)
            _coconut_match_set_name_p0 = _coconut_match_temp_1[0]  #289 (line in Coconut source)
            _coconut_match_set_name_p1 = _coconut_match_temp_1[1]  #289 (line in Coconut source)
            if _coconut_match_kwargs:  #289 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p0, p1))', _coconut_match_args, _coconut_match_kwargs)  #289 (line in Coconut source)
            p0 = _coconut_match_set_name_p0  #289 (line in Coconut source)
            p1 = _coconut_match_set_name_p1  #289 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #289 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p0, p1))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #289 (line in Coconut source)
            return (p1, curve_add(n, p0, p1, step))  #290 (line in Coconut source)

    large = iterate(  #289 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((p1, curve_add(n, p0, p1, step))) for [p0, p1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), (  #290 (line in Coconut source)
            curve_multiply(n, a24, first * _WHEEL, q),  #292 (line in Coconut source)
            curve_multiply(n, a24, (first + 1) * _WHEEL, q)))  #293 (line in Coconut source)
    product = reduce(  #296 (line in Coconut source)
        lambda acc, x: acc * x % n, (  #297 (line in Coconut source)
            x1 * z2 - x2 * z1  #299 (line in Coconut source)
            for (x1, z1), _ in _coconut_iter_getitem(large, _coconut.slice(None, b2 // _WHEEL - first + 1))  #300 (line in Coconut source)
            for x2, z2 in small),  #301 (line in Coconut source)
        1)  #303 (line in Coconut source)
    factor = _gcd(n, product)  #305 (line in Coconut source)
    return factor if 1 < factor < n else None  #306 (line in Coconut source)


#: by the number of digits of the factor to look for: the bounds of a curve, and how many to try
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_curve)  #271 (line in Coconut source)


_CURVES: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, (_coconut.typing.Tuple[int, int, int])])] = [  #310 (line in Coconut source)
    (0, (210, 1000, 7)),  #311 (line in Coconut source)
    (12, (400, 40000, 10)),  #312 (line in Coconut source)
    (15, (2000, 200000, 25)),  #313 (line in Coconut source)
    (20, (11000, 1100000, 90)),  #314 (line in Coconut source)
    (25, (50000, 5000000, 300)),  #315 (line in Coconut source)
    (30, (250000, 25000000, 700)),  #316 (line in Coconut source)
    (35, (1000000, 100000000, 1800)),  #317 (line in Coconut source)
    (40, (3000000, 300000000, 5100)),  #318 (line in Coconut source)
    (45, (11000000, 1100000000, 10600)),  #319 (line in Coconut source)
    (50, (43000000, 4300000000, 19300)),  #320 (line in Coconut source)
    (55, (110000000, 11000000000, 49000)),  #321 (line in Coconut source)
    (60, (260000000, 26000000000, 124000)),  #322 (line in Coconut source)
    (65, (850000000, 85000000000, 210000)),  #323 (line in Coconut source)
    (70, (2900000000, 290000000000, 340000))]  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #310 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def find_factor(n: int, digits: int=8, s: int=6) -> int:  #328 (line in Coconut source)
    """A factor of a composite n without small ones, that isn't a power."""  #329 (line in Coconut source)
    while True:  #328 (line in Coconut source)
        b1, b2, tries = [parameters for d, parameters in _CURVES if d < digits][-1]  #330 (line in Coconut source)
        found = (  #331 (line in Coconut source)
            (filter)(None,  #334 (line in Coconut source)
            (map)(_coconut_partial(_try_curve, n, b1, b2),  #333 (line in Coconut source)
            range(s, s + tries))))  #332 (line in Coconut source)
        factor = next(found, None)  #336 (line in Coconut source)
        if factor is not None:  #337 (line in Coconut source)
            return factor  #337 (line in Coconut source)
        try:  #337 (line in Coconut source)
            _coconut_tre_check_0 = find_factor is _coconut_recursive_func_3  #337 (line in Coconut source)
        except _coconut.NameError:  #337 (line in Coconut source)
            _coconut_tre_check_0 = False  #337 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #337 (line in Coconut source)
            (n, digits, s,) = (n, digits + 5, s + tries,)  #337 (line in Coconut source)
            continue  #337 (line in Coconut source)
        else:  #337 (line in Coconut source)
            return _coconut_tail_call_of(find_factor)(n, digits + 5, s + tries)  #337 (line in Coconut source)
        return None  #328 (line in Coconut source)


_coconut_recursive_func_3 = find_factor  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(find_factor)  #328 (line in Coconut source)


def rough_factors(n: int) -> _coconut.typing.Sequence[int]:  #340 (line in Coconut source)
    """The prime factors of an n that has none up to _LIMIT, in order."""  #341 (line in Coconut source)
    if n < _LIMIT**2 or is_probable_prime(n):  #342 (line in Coconut source)
        return [n,] if n > 1 else []  #343 (line in Coconut source)
    base, k = highestPower(n)  #344 (line in Coconut source)
    if k > 1:  #345 (line in Coconut source)
        return [p for p in rough_factors(base) for _ in range(k)]  #346 (line in Coconut source)
    factor = find_factor(n)  #347 (line in Coconut source)
    return sorted([*rough_factors(factor), *rough_factors(n // factor)])  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rough_factors)  #340 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def factor_int(n: int) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]:  #351 (line in Coconut source)
    """The prime factors of n, in order, and how many times each divides it."""  #352 (line in Coconut source)
    if n == 0:  #353 (line in Coconut source)
        return _coconut_tail_call_of(error)("0 has no prime factorisation")  #354 (line in Coconut source)

    def split(state: (_coconut.typing.Tuple[int, _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]]), p: int) -> (_coconut.typing.Tuple[int, _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]]):  #356 (line in Coconut source)
        m, found = state  #357 (line in Coconut source)
        k, rest = split_off(p, m)  #358 (line in Coconut source)
        return rest, [*found, (p, k)]  #359 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(split, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #356 (line in Coconut source)


    m = abs(n)  #361 (line in Coconut source)
    small = [p for p in small_primes(2, min(_isqrt(m), _LIMIT)) if m % p == 0]  #362 (line in Coconut source)
    rest, found = reduce(split, small, (m, []))  #363 (line in Coconut source)
    large = rough_factors(rest)  #364 (line in Coconut source)
    return [*found, *((p, large.count(p)) for p in sorted(set(large)))]  #365 (line in Coconut source)


# Counting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factor_int)  #351 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def prime_count(n: int) -> int:  #371 (line in Coconut source)
    """
    How many primes there are up to n, in O(n ** (3/4)): how many ints up to each n // i (and up
    to each of the small ones that those are) are left when the multiples of each prime have been
    crossed out in turn.
    """  #376 (line in Coconut source)
    if n < _LIMIT:  #377 (line in Coconut source)
        return _coconut_tail_call_of(_bisect_right)(SMALL_PRIMES, n)  #378 (line in Coconut source)
    root = _isqrt(n)  #379 (line in Coconut source)
    small = list(range(-1, root))  #380 (line in Coconut source)
    large = [0, *(n // i - 1 for i in range(1, root + 1))]  #381 (line in Coconut source)

    def cross_out(p: int):  #383 (line in Coconut source)
        before = small[p - 1]  #384 (line in Coconut source)
        last = min(root, n // (p * p))  #385 (line in Coconut source)
        middle = min(last, root // p)  #386 (line in Coconut source)
        rest = n // p  #387 (line in Coconut source)
        large[1:last + 1] = [x - y + before for x, y in zip(large[1:middle + 1], large[p::p])] + [large[i] - small[rest // i] + before for i in range(middle + 1, last + 1)]  # NOQA (a local array)  #388 (line in Coconut source)
        if p * p <= root:  #391 (line in Coconut source)
            small[p * p:] = [small[i] - small[i // p] + before for i in range(p * p, root + 1)]  # NOQA (a local array)  #392 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(cross_out, None, lambda: {"int": lambda: int})  #383 (line in Coconut source)


    (  #396 (line in Coconut source)
        (consume)(  #399 (line in Coconut source)
        (map)(cross_out,  #398 (line in Coconut source)
        primes_between(2, root))))  #397 (line in Coconut source)
    return large[1]  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prime_count)  #371 (line in Coconut source)


def approximate_nth_prime(n: int) -> int:  #404 (line in Coconut source)
    """Not much less than the n'th prime, up to a million million, as arithmoi works it out."""  #405 (line in Coconut source)
    x = float(max(n, 3))  #406 (line in Coconut source)
    l = _log(x)  #407 (line in Coconut source)
    ll = _log(l)  #408 (line in Coconut source)
    li = 1 / l  #409 (line in Coconut source)
    l2 = ll * ll  #410 (line in Coconut source)
    return max(1, int(  #411 (line in Coconut source)
        x * (  #412 (line in Coconut source)
            l + ll - 1 + li * (  #413 (line in Coconut source)
                ll - 2 - li * (  #414 (line in Coconut source)
                    ll * (0.3 + li * (1 + 0.02970812 * l2 * l2 * l2 * li))  #415 (line in Coconut source)
                    + 8.725 * (ll - 2.749) * (ll - 3.892) * li))  #416 (line in Coconut source)
        ) + l * ll + 35))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approximate_nth_prime)  #404 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def nth_prime(n: int) -> int:  #423 (line in Coconut source)
    if n < 1:  #424 (line in Coconut source)
        return _coconut_tail_call_of(error)("Prime indexing starts at 1")  #425 (line in Coconut source)
    if n <= len(SMALL_PRIMES):  #426 (line in Coconut source)
        return SMALL_PRIMES[n - 1]  #427 (line in Coconut source)
    guess = approximate_nth_prime(n)  #428 (line in Coconut source)
    missing = n - prime_count(guess)  #429 (line in Coconut source)
    return (  #430 (line in Coconut source)
        _coconut_iter_getitem(primes_from(guess + 1), missing - 1)  #431 (line in Coconut source)
        if missing > 0  #432 (line in Coconut source)
        else _coconut_iter_getitem(primes_down_from(guess), -missing))  #433 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nth_prime)  #423 (line in Coconut source)
