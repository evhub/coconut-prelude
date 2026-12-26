#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x388ecf08

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Primes/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prime, and the UniqueFactorisation class, for Math.NumberTheory.Primes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from math import prod as _prod  #6 (line in Coconut source)

from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Functor  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.instances import noInstance  #9 (line in Coconut source)
from prelude.base.show import showParen  #10 (line in Coconut source)
from prelude.base.show import shows  #10 (line in Coconut source)
from prelude.base.show import showString  #10 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import factor_int  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import is_prime  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import nth_prime  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import prime_count  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import primes_between  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import primes_down_from  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import primes_from  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_Prime(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('unPrime',)  #24 (line in Coconut source)
        def __new__(cls, unPrime: '_coconut_typevar_A_0'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def unPrime(self) -> '_coconut_typevar_A_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_Prime(_coconut.NamedTuple("Prime", [("unPrime", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
@deriving(Ord, Read, Functor)  #23 (line in Coconut source)
class Prime(_coconut_data_fields_Prime[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    newtype Prime a = Prime { unPrime :: a }
    -- a prime number, or a prime of another type (such as GaussianInteger). isPrime, nextPrime,
    --  and precPrime make one.

    The primes are an Enum, so ranges of them have only primes in them, and are found with a
    sieve; fromEnum counts the primes up to one, and toEnum(n, Prime) is the n'th.
    """  #32 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('unPrime',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        unPrime: _coconut_typevar_A_0  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPrime,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #34 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(shows(self.unPrime), (showString("Prime "), 0, False)))  #35 (line in Coconut source)


    @_coconut_tco  # type: ignore  #37 (line in Coconut source)
    def __succ__(self) -> Prime[_coconut_typevar_A_0]:  # type: ignore  #37 (line in Coconut source)
        return _coconut_tail_call_of(nextPrime)(self.unPrime + 1)  # type: ignore  #37 (line in Coconut source)


    @_coconut_tco  # type: ignore  #39 (line in Coconut source)
    def __pred__(self) -> Prime[_coconut_typevar_A_0]:  # type: ignore  #39 (line in Coconut source)
        if self.unPrime > 2:  # type: ignore  #39 (line in Coconut source)
            return _coconut_tail_call_of(precPrime)(self.unPrime - 1)  # type: ignore  #39 (line in Coconut source)
        return _coconut_tail_call_of(error)("Enum.pred{Prime}: tried to take `pred' of 2")  # type: ignore  #39 (line in Coconut source)


    @_coconut_tco  # type: ignore  #45 (line in Coconut source)
    def __fromEnum__(self) -> int:  # type: ignore  #45 (line in Coconut source)
        return _coconut_tail_call_of(prime_count)(self.unPrime)  # type: ignore  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __toEnum__(n: int) -> T.Any:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Prime)(nth_prime(n))  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def __minBound__() -> T.Any:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Prime)(2)  #51 (line in Coconut source)


    def __enumFrom__(self) -> _coconut.typing.Iterable[T.Any]:  # type: ignore  #53 (line in Coconut source)
        return map(Prime, primes_from(self.unPrime))  # type: ignore  #53 (line in Coconut source)


    def __enumFromTo__(self, last: Prime[_coconut_typevar_A_0]) -> _coconut.typing.Sequence[T.Any]:  #55 (line in Coconut source)
        return map(Prime, primes_between(self.unPrime, last.unPrime))  # type: ignore  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __enumFromThen__(self, second: Prime[_coconut_typevar_A_0]) -> _coconut.typing.Iterable[T.Any]:  #58 (line in Coconut source)
        """The primes that are a multiple of the first step away."""  #59 (line in Coconut source)
        return _coconut_tail_call_of(self._every)(second, self.__enumFrom__())  #60 (line in Coconut source)


    def __enumFromThenTo__(self, second: Prime[_coconut_typevar_A_0], last: Prime[_coconut_typevar_A_0]) -> _coconut.typing.Iterable[T.Any]:  #62 (line in Coconut source)
        final = last.unPrime  #63 (line in Coconut source)
        return (takewhile)((lambda p: p.unPrime <= final) if second.unPrime >= self.unPrime else (lambda p: p.unPrime >= final), self._every(second, self.__enumFrom__()))  # type: ignore  #64 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def _every(self, second: Prime[_coconut_typevar_A_0], up: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #70 (line in Coconut source)
        start: T.Any = self.unPrime  #71 (line in Coconut source)
        step = second.unPrime - start  #72 (line in Coconut source)
        if step == 0:  #73 (line in Coconut source)
            return _coconut_tail_call_of(iterate)(ident, self)  #74 (line in Coconut source)
        return (filter)(lambda p: (p.unPrime - start) % step == 0, (  #77 (line in Coconut source)
            up if step > 0 else map(Prime, primes_down_from(start))))  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPrime',))  #75 (line in Coconut source)

class UniqueFactorisation(T.Protocol):  #80 (line in Coconut source)
    """
    class Num a => UniqueFactorisation a where
        factorise :: a -> [(Prime a, Word)]
        isPrime   :: a -> Maybe (Prime a)
    """  #85 (line in Coconut source)
    def __factorise__(self) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[T.Any], int])]:  #86 (line in Coconut source)
        ...  #86 (line in Coconut source)

    def __isPrime__(self) -> Maybe[Prime[T.Any]]:  #87 (line in Coconut source)
        ...  #87 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #87 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #87 (line in Coconut source)

if TYPE_CHECKING:  #90 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def factorise(n: _coconut_typevar_A_1) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[_coconut_typevar_A_1], int])]:  #90 (line in Coconut source)
        """
    factorise :: UniqueFactorisation a => a -> [(Prime a, Word)]
    -- the prime factors of a number, and how many times each divides it; their product is the
    --  number itself, up to its sign (or another unit). For an int, they're in order.

    Small factors are found by trying them, and large ones with elliptic curves: an int with two
    prime factors of 15 digits takes a fraction of a second, and of 25, a minute or so.
    """  #90 (line in Coconut source)

        if _coconut.isinstance(n, int):  # type: ignore  #100 (line in Coconut source)
            _coconut_case_n_0 = n  # type: ignore  #100 (line in Coconut source)
            return [(Prime(p), k) for p, k in factor_int(_coconut_case_n_0)]  # type: ignore  #100 (line in Coconut source)
        if (defines)(n, "__factorise__"):  #101 (line in Coconut source)
            _coconut_case_x_0 = n  #101 (line in Coconut source)
            return method(_coconut_case_x_0, "__factorise__")()  #101 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #102 (line in Coconut source)
        return noInstance("UniqueFactorisation", _coconut_case_x_1)  #102 (line in Coconut source)


else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('0 n')  #90 (line in Coconut source)
    def factorise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """
    factorise :: UniqueFactorisation a => a -> [(Prime a, Word)]
    -- the prime factors of a number, and how many times each divides it; their product is the
    --  number itself, up to its sign (or another unit). For an int, they're in order.

    Small factors are found by trying them, and large ones with elliptic curves: an int with two
    prime factors of 15 digits takes a fraction of a second, and of 25, a minute or so.
    """  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #90 (line in Coconut source)
        if not _coconut_match_check_0:  # type: ignore  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  # type: ignore  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  # type: ignore  #100 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, int):  # type: ignore  #100 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0  # type: ignore  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #100 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #100 (line in Coconut source)
                n = _coconut_match_set_name_n  # type: ignore  #100 (line in Coconut source)

                return [(Prime(p), k) for p, k in factor_int(n)]  # type: ignore  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)
                if (defines)(x, "__factorise__"):  #101 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__factorise__"))()  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut_match_check_0 = False  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("UniqueFactorisation", x)  #102 (line in Coconut source)



        if _coconut_match_check_0 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def factorise[A]', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




if TYPE_CHECKING:  #105 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def isPrime(n: _coconut_typevar_A_2) -> Maybe[Prime[_coconut_typevar_A_2]]:  #105 (line in Coconut source)
        """
    isPrime :: UniqueFactorisation a => a -> Maybe (Prime a)
    -- a number as a Prime, if it's one, for which ints are given the Baillie-PSW test (which no
    --  composite number is known to pass; isCertifiedPrime is certain)
    """  #105 (line in Coconut source)

        if _coconut.isinstance(n, int):  # type: ignore  #112 (line in Coconut source)
            _coconut_case_n_1 = n  # type: ignore  #112 (line in Coconut source)
            return Just(Prime(abs(_coconut_case_n_1))) if is_prime(abs(_coconut_case_n_1)) else nothing  # type: ignore  #112 (line in Coconut source)
        if (defines)(n, "__isPrime__"):  #113 (line in Coconut source)
            _coconut_case_x_2 = n  #113 (line in Coconut source)
            return method(_coconut_case_x_2, "__isPrime__")()  #113 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #114 (line in Coconut source)
        return noInstance("UniqueFactorisation", _coconut_case_x_3)  #114 (line in Coconut source)


else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 n')  #105 (line in Coconut source)
    def isPrime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    isPrime :: UniqueFactorisation a => a -> Maybe (Prime a)
    -- a number as a Prime, if it's one, for which ints are given the Baillie-PSW test (which no
    --  composite number is known to pass; isCertifiedPrime is certain)
    """  #105 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_1:  # type: ignore  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  # type: ignore  #112 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  # type: ignore  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, int):  # type: ignore  #112 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3  # type: ignore  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #112 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #112 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #112 (line in Coconut source)
                n = _coconut_match_set_name_n  # type: ignore  #112 (line in Coconut source)

                if is_prime(abs(n)):  # type: ignore  #112 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(Prime(abs(n)))  # type: ignore  #112 (line in Coconut source)
                return nothing  # type: ignore  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #113 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)
                if (defines)(x, "__isPrime__"):  #113 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__isPrime__"))()  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut_match_check_1 = False  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("UniqueFactorisation", x)  #114 (line in Coconut source)



        if _coconut_match_check_1 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isPrime[A]', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




@_coconut_tco  #117 (line in Coconut source)
def factorBack(factors: _coconut.typing.Iterable[(_coconut.typing.Tuple[Prime[T.Any], int])]) -> T.Any:  #117 (line in Coconut source)
    """
    factorBack :: Num a => [(Prime a, Word)] -> a
    -- the opposite of factorise
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_prod)((p.unPrime**k for p, k in factors))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factorBack)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def nextPrime(n: int) -> Prime[int]:  #125 (line in Coconut source)
    """
    nextPrime :: (Bits a, Integral a, UniqueFactorisation a) => a -> Prime a
    -- the smallest prime that isn't less than n
    """  #129 (line in Coconut source)
    if n <= 2:  #130 (line in Coconut source)
        return _coconut_tail_call_of(Prime)(2)  #130 (line in Coconut source)
    return _coconut_tail_call_of(Prime)(next(filter(is_prime, count(n | 1, 2))))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextPrime)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def precPrime(n: int) -> Prime[int]:  #133 (line in Coconut source)
    """
    precPrime :: (Bits a, Integral a, UniqueFactorisation a) => a -> Prime a
    -- the largest prime that isn't more than n
    """  #137 (line in Coconut source)
    if n < 2:  #138 (line in Coconut source)
        return _coconut_tail_call_of(error)("precPrime: tried to take `precPrime` of an argument less than 2")  #139 (line in Coconut source)
    if n == 2:  #140 (line in Coconut source)
        return _coconut_tail_call_of(Prime)(2)  #140 (line in Coconut source)
    return _coconut_tail_call_of(Prime)(next(filter(is_prime, count(n - 1 | 1, -2))))  #140 (line in Coconut source)


#: primes :: Integral a => [Prime a]
#: all of them, by a sieve that goes on for as long as it's asked for more
if not TYPE_CHECKING: _coconut_lazy_annotate_def(precPrime)  #133 (line in Coconut source)


primes: _coconut.typing.Iterable[Prime[int]] = map(Prime, primes_from(2))  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def toPrimeIntegral(p: Prime[_coconut_typevar_A_3]) -> Maybe[Prime[_coconut_typevar_A_3]]:  #148 (line in Coconut source)
    """
    toPrimeIntegral :: (Integral a, Integral b, Bits a, Bits b) => Prime a -> Maybe (Prime b)
    -- to another type of ints, if the prime fits into it, as it always does here
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(Just)(p)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPrimeIntegral)  #148 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "primes",  #157 (line in Coconut source)
    "Prime",  #158 (line in Coconut source)
    "UniqueFactorisation",  #159 (line in Coconut source)
    "factorise",  #160 (line in Coconut source)
    "isPrime",  #161 (line in Coconut source)
    "factorBack",  #162 (line in Coconut source)
    "nextPrime",  #163 (line in Coconut source)
    "precPrime",  #164 (line in Coconut source)
    "toPrimeIntegral"]  #165 (line in Coconut source)
