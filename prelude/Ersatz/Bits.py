#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd55e12ab

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Ersatz/Bits.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Bits: numbers made of Bits.

Bits is a natural number of any size, whose sums and products have as many
bits as they need. Bit1 to Bit8 are numbers of a fixed size, whose results are cut off
at it, and which are the types that exists makes numbers of:

    @do
    async def factors(n: int) -> State[SAT, (Bit4; Bit4)]:
        x, y = await exists(type (Bit4; Bit4))
        await assert_((bits(x) * y === n) & (1 <? x) & (1 <? y))
        return pure((x, y))

An int is encoded when it's added to or compared with one.
"""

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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.foldable import traverse  #19 (line in Coconut source)
from prelude.base.foldable import toList  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.instances import noInstance  #21 (line in Coconut source)
from prelude.base.show import showParen  #22 (line in Coconut source)
from prelude.base.show import showsPrec  #22 (line in Coconut source)
from prelude.base.show import showString  #22 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Control.Monad.State import State  #24 (line in Coconut source)
from prelude.Data.List import repeat  #25 (line in Coconut source)
from prelude.Ersatz.Bit import and_  #26 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #26 (line in Coconut source)
from prelude.Ersatz.Bit import bool_  #26 (line in Coconut source)
from prelude.Ersatz.Bit import false  #26 (line in Coconut source)
from prelude.Ersatz.Bit import not_  #26 (line in Coconut source)
from prelude.Ersatz.Bit import or_  #26 (line in Coconut source)
from prelude.Ersatz.Bit import true  #26 (line in Coconut source)
from prelude.Ersatz.Codec import decode  #27 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import Literal  #28 (line in Coconut source)
from prelude.Ersatz.Solution import Solution  #29 (line in Coconut source)
from prelude.Ersatz.Variable import literally  #30 (line in Coconut source)


class Number():  #33 (line in Coconut source)
    """
    What Bits and Bit1 to Bit8 share: arithmetic, with each other and with
    ints, comparisons, and codecs. They're all compared as numbers.
    """  #37 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)

    def __bits__(self) -> Bits:  #40 (line in Coconut source)
        raise NotImplementedError  #41 (line in Coconut source)


    def _fit(self, x: Bits) -> T.Self:  #43 (line in Coconut source)
        """A number of this type, from any number."""  #44 (line in Coconut source)
        raise NotImplementedError  #45 (line in Coconut source)


    @_coconut_tco  # type: ignore  #47 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[Number, int]) -> T.Self:  # type: ignore  #47 (line in Coconut source)
        return _coconut_tail_call_of(self._fit)(addBits(false, self, other))  #48 (line in Coconut source)


    def __radd__(self, other: int) -> T.Self:  #50 (line in Coconut source)
        return self + other  #50 (line in Coconut source)


    @_coconut_tco  # type: ignore  #52 (line in Coconut source)
    def __mul__(self, other: _coconut.typing.Union[Number, int]) -> T.Self:  # type: ignore  #52 (line in Coconut source)
        return _coconut_tail_call_of(self._fit)(_times(bits(self), bits(other)))  #53 (line in Coconut source)


    def __rmul__(self, other: int) -> T.Self:  # type: ignore  #55 (line in Coconut source)
        return self * other  # type: ignore  #55 (line in Coconut source)

    @_coconut_tco  #56 (line in Coconut source)
    def __sub__(self, other: _coconut.typing.Union[Number, int]) -> T.Self:  #56 (line in Coconut source)
        return _coconut_tail_call_of(self._minus)(self, other)  #56 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def __rsub__(self, other: int) -> T.Self:  #57 (line in Coconut source)
        return _coconut_tail_call_of(self._minus)(other, self)  #57 (line in Coconut source)

    def __abs__(self) -> T.Self:  #58 (line in Coconut source)
        return self  #58 (line in Coconut source)

    @_coconut_tco  #59 (line in Coconut source)
    def __signum__(self) -> T.Self:  #59 (line in Coconut source)
        return _coconut_tail_call_of(self._fit)(Bits([or_(unbits(self)),]))  #59 (line in Coconut source)


    def _minus(self, x: _coconut.typing.Union[Number, int], y: _coconut.typing.Union[Number, int]) -> T.Self:  #61 (line in Coconut source)
        raise NotImplementedError  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __equatable__(self, other: T.Any) -> Bit:  #64 (line in Coconut source)
        return _coconut_tail_call_of(and_)([~(x ^ y) for x, y in _aligned(unbits(self), unbits(other))])  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __below__(self, other: T.Any) -> Bit:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_ordered)(  #67 (line in Coconut source)
            false, unbits(self), unbits(other))  #68 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __notAbove__(self, other: T.Any) -> Bit:  #71 (line in Coconut source)
        return _coconut_tail_call_of(_ordered)(true, unbits(self), unbits(other))  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __decode__(self, solution: Solution) -> Maybe[int]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(((asTypeOf)(traverse(_coconut_partial(decode, solution), unbits(self)), nothing)).__fmap__)(  #75 (line in Coconut source)
            lambda values: sum((int(x) << n for n, x in enumerate(values))))  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

def _ordered(orEqual: Bit, xs: _coconut.typing.Sequence[Bit], ys: _coconut.typing.Sequence[Bit]) -> Bit:  #80 (line in Coconut source)
    """Compare numbers whose lowest bits are first: the highest that differ decide."""  #81 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_lambda_0 = (lambda lower, _coconut_lambda_arg_1: ([((lower & ~(x ^ y)) | (~x & y)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #83 (line in Coconut source)
    else:  #82 (line in Coconut source)
        @_coconut_match_params('2 lower, _coconut_match_arg_1')  #82 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_set_name_lower = _coconut.unmatched  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #82 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #82 (line in Coconut source)
                lower = _coconut.unmatched  #83 (line in Coconut source)
                x = _coconut.unmatched  #83 (line in Coconut source)
                y = _coconut.unmatched  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("lower" not in _coconut_match_kwargs)):  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (lower, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
            _coconut_match_set_name_lower = _coconut_match_args[0]  #82 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #82 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (lower, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #82 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #82 (line in Coconut source)
            if _coconut_match_kwargs:  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (lower, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
            lower = _coconut_match_set_name_lower  #82 (line in Coconut source)
            x = _coconut_match_set_name_x  #82 (line in Coconut source)
            y = _coconut_match_set_name_y  #82 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #82 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (lower, (x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)
            return (lower & ~(x ^ y)) | (~x & y)  #83 (line in Coconut source)

    return reduce(  #82 (line in Coconut source)
        (((lambda lower, _coconut_lambda_arg_1: ([((lower & ~(x ^ y)) | (~x & y)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _aligned(xs, ys), orEqual)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordered)  #80 (line in Coconut source)


def _aligned(xs: _coconut.typing.Sequence[Bit], ys: _coconut.typing.Sequence[Bit]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Bit, Bit])]:  #87 (line in Coconut source)
    return (list)(zip_longest(xs, ys, fillvalue=false))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aligned)  #87 (line in Coconut source)


class Bits(_coconut.NamedTuple("Bits", [("getBits", '_coconut.typing.Sequence[Bit]')]), Number):  #91 (line in Coconut source)
    """
    newtype Bits = Bits { _getBits :: [Bit] }
    -- a natural number, from its lowest bit. A difference that would be negative is 0
    """  #95 (line in Coconut source)

    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('getBits',)  #91 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        getBits: _coconut.typing.Sequence[Bit]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBits,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #91 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #91 (line in Coconut source)
        __iter_getitem__ = None  #91 (line in Coconut source)

    def __bits__(self) -> Bits:  #97 (line in Coconut source)
        return self  #97 (line in Coconut source)

    def _fit(self, x: Bits) -> Bits:  #98 (line in Coconut source)
        return x  #98 (line in Coconut source)

    @_coconut_tco  #99 (line in Coconut source)
    def _minus(self, x: _coconut.typing.Union[Number, int], y: _coconut.typing.Union[Number, int]) -> Bits:  #99 (line in Coconut source)
        return _coconut_tail_call_of(subBits)(x, y)  #99 (line in Coconut source)


    @staticmethod  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def __encode__(n: int) -> Bits:  #102 (line in Coconut source)
        if n >= 0:  #104 (line in Coconut source)
            return Bits([bool_(bool(n >> i & 1)) for i in range(n.bit_length())])  #103 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"a Bits can't be negative, like {n}")  #105 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #108 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #108 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, list(self.getBits)), (showString("Bits "), 0, False)))  #109 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBits',))  #108 (line in Coconut source)

class Word(Number):  #113 (line in Coconut source)
    """The base class of Bit1 to Bit8, data types of Bits from the highest one to the lowest."""  #114 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)

    def __bits__(self) -> Bits:  #117 (line in Coconut source)
        return Bits(_fields(self)[::-1])  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def _fit(self, x: Bits) -> T.Self:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_word)(type(self), x)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def _minus(self, x: _coconut.typing.Union[Number, int], y: _coconut.typing.Union[Number, int]) -> T.Self:  #121 (line in Coconut source)
        """x + ~y + 1, all but its last carry."""  #122 (line in Coconut source)
        _coconut_where_padded_0 = _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: unbits(y), lambda: repeat(false))))  #126 (line in Coconut source)

        return _coconut_tail_call_of(self._fit)(  #123 (line in Coconut source)
            addBits(true, x, Bits([~bit for bit, _ in zip(_coconut_where_padded_0, _fields(self))])))  #124 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __neg__(self) -> T.Self:  #128 (line in Coconut source)
        return _coconut_tail_call_of(self._minus)(0, self)  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __and__(self, other: T.Self) -> T.Self:  #130 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)((_coconut.operator.and_), self, other)  #130 (line in Coconut source)

    @_coconut_tco  #131 (line in Coconut source)
    def __or__(self, other: T.Self) -> T.Self:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)((_coconut.operator.or_), self, other)  #131 (line in Coconut source)

    @_coconut_tco  #132 (line in Coconut source)
    def __xor__(self, other: T.Self) -> T.Self:  #132 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)((_coconut.operator.xor), self, other)  #132 (line in Coconut source)

    @_coconut_tco  #133 (line in Coconut source)
    def __invert__(self) -> T.Self:  #133 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*map(not_, _fields(self)))  #133 (line in Coconut source)


    @classmethod  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def __encode__(cls, n: int) -> T.Self:  #136 (line in Coconut source)
        return _coconut_tail_call_of(_word)(cls, Bits([  #136 (line in Coconut source)
            bool_(bool(n >> i & 1)) for i in range(len(_names(cls)))]))  #137 (line in Coconut source)


    @classmethod  #140 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def __literally__(cls, one: State[T.Any, Literal]) -> T.Any:  #141 (line in Coconut source)
        return _coconut_tail_call_of(traverse(lambda _: literally(Bit, one), _names(cls)).__fmap__)(lambda fields: cls(*fields))  #142 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #142 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #142 (line in Coconut source)

def _names(cls: T.Any) -> T.Tuple[str, ...]:  #145 (line in Coconut source)
    return cls._fields  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #145 (line in Coconut source)


def _fields(x: T.Any) -> T.Tuple[Bit, ...]:  #148 (line in Coconut source)
    return tuple(x)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #148 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _word(cls: T.Any, x: Bits) -> T.Any:  #151 (line in Coconut source)
    """The lowest bits of a number."""  #152 (line in Coconut source)
    return _coconut_tail_call_of(cls)(  #153 (line in Coconut source)
        *(reversed)(  #156 (line in Coconut source)
        (list)(_coconut_iter_getitem((_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #155 (line in Coconut source)
        (lambda: unbits(x), lambda: repeat(false))))), _coconut.slice(None, len(_names(cls)))))))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #151 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _bitwise(op: _coconut.typing.Callable[[Bit, Bit], Bit], x: T.Any, y: T.Any) -> T.Any:  #160 (line in Coconut source)
    return _coconut_tail_call_of(type(x))(*map(op, _fields(x), _fields(y)))  #161 (line in Coconut source)


# Haskell's Bit1 to Bit8, whose Decoded types are Word8:
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitwise)  #160 (line in Coconut source)


class Bit1(_coconut.NamedTuple("Bit1", [("b0", 'Bit')]), Word):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('b0',)  #165 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #165 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #165 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        b0: Bit  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b0,) = _coconut.data_field_getters(1)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #165 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #165 (line in Coconut source)
        __iter_getitem__ = None  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b0',))  #165 (line in Coconut source)
class Bit2(_coconut.NamedTuple("Bit2", [("b1", 'Bit'), ("b0", 'Bit')]), Word):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('b1', 'b0')  #166 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #166 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #166 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        b1: Bit  #166 (line in Coconut source)
        b0: Bit  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b1, b0,) = _coconut.data_field_getters(2)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #166 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #166 (line in Coconut source)
        __iter_getitem__ = None  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b1', 'b0'))  #166 (line in Coconut source)
class Bit3(_coconut.NamedTuple("Bit3", [("b2", 'Bit'), ("b1", 'Bit'), ("b0", 'Bit')]), Word):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('b2', 'b1', 'b0')  #167 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #167 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #167 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        b2: Bit  #167 (line in Coconut source)
        b1: Bit  #167 (line in Coconut source)
        b0: Bit  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b2, b1, b0,) = _coconut.data_field_getters(3)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #167 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #167 (line in Coconut source)
        __iter_getitem__ = None  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b2', 'b1', 'b0'))  #167 (line in Coconut source)
class Bit4(_coconut.NamedTuple("Bit4", [("b3", 'Bit'), ("b2", 'Bit'), ("b1", 'Bit'), ("b0", 'Bit')]), Word):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('b3', 'b2', 'b1', 'b0')  #168 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        b3: Bit  #168 (line in Coconut source)
        b2: Bit  #168 (line in Coconut source)
        b1: Bit  #168 (line in Coconut source)
        b0: Bit  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b3, b2, b1, b0,) = _coconut.data_field_getters(4)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #168 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #168 (line in Coconut source)
        __iter_getitem__ = None  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b3', 'b2', 'b1', 'b0'))  #168 (line in Coconut source)
class Bit5(_coconut.NamedTuple("Bit5", [("b4", 'Bit'), ("b3", 'Bit'), ("b2", 'Bit'), ("b1", 'Bit'), ("b0", 'Bit')]), Word):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('b4', 'b3', 'b2', 'b1', 'b0')  #169 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        b4: Bit  #169 (line in Coconut source)
        b3: Bit  #169 (line in Coconut source)
        b2: Bit  #169 (line in Coconut source)
        b1: Bit  #169 (line in Coconut source)
        b0: Bit  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b4, b3, b2, b1, b0,) = _coconut.data_field_getters(5)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #169 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #169 (line in Coconut source)
        __iter_getitem__ = None  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b4', 'b3', 'b2', 'b1', 'b0'))  #169 (line in Coconut source)
class Bit6(_coconut.NamedTuple("Bit6", [("b5", 'Bit'), ("b4", 'Bit'), ("b3", 'Bit'), ("b2", 'Bit'), ("b1", 'Bit'), ("b0", 'Bit')]), Word):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('b5', 'b4', 'b3', 'b2', 'b1', 'b0')  #170 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        b5: Bit  #170 (line in Coconut source)
        b4: Bit  #170 (line in Coconut source)
        b3: Bit  #170 (line in Coconut source)
        b2: Bit  #170 (line in Coconut source)
        b1: Bit  #170 (line in Coconut source)
        b0: Bit  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b5, b4, b3, b2, b1, b0,) = _coconut.data_field_getters(6)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #170 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #170 (line in Coconut source)
        __iter_getitem__ = None  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b5', 'b4', 'b3', 'b2', 'b1', 'b0'))  #170 (line in Coconut source)
class Bit7(_coconut.NamedTuple("Bit7", [("b6", 'Bit'), ("b5", 'Bit'), ("b4", 'Bit'), ("b3", 'Bit'), ("b2", 'Bit'), ("b1", 'Bit'), ("b0", 'Bit')]), Word):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('b6', 'b5', 'b4', 'b3', 'b2', 'b1', 'b0')  #171 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #171 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #171 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        b6: Bit  #171 (line in Coconut source)
        b5: Bit  #171 (line in Coconut source)
        b4: Bit  #171 (line in Coconut source)
        b3: Bit  #171 (line in Coconut source)
        b2: Bit  #171 (line in Coconut source)
        b1: Bit  #171 (line in Coconut source)
        b0: Bit  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b6, b5, b4, b3, b2, b1, b0,) = _coconut.data_field_getters(7)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #171 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #171 (line in Coconut source)
        __iter_getitem__ = None  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b6', 'b5', 'b4', 'b3', 'b2', 'b1', 'b0'))  #171 (line in Coconut source)


class Bit8(_coconut.NamedTuple("Bit8", [("b7", 'Bit'), ("b6", 'Bit'), ("b5", 'Bit'), ("b4", 'Bit'), ("b3", 'Bit'), ("b2", 'Bit'), ("b1", 'Bit'), ("b0", 'Bit')]),  #174 (line in Coconut source)
    Word):  #183 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('b7', 'b6', 'b5', 'b4', 'b3', 'b2', 'b1', 'b0')  #174 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #174 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #174 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        b7: Bit  #174 (line in Coconut source)
        b6: Bit  #174 (line in Coconut source)
        b5: Bit  #174 (line in Coconut source)
        b4: Bit  #174 (line in Coconut source)
        b3: Bit  #174 (line in Coconut source)
        b2: Bit  #174 (line in Coconut source)
        b1: Bit  #174 (line in Coconut source)
        b0: Bit  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b7, b6, b5, b4, b3, b2, b1, b0,) = _coconut.data_field_getters(8)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #174 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #174 (line in Coconut source)
        __iter_getitem__ = None  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b7', 'b6', 'b5', 'b4', 'b3', 'b2', 'b1', 'b0'))  #174 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def bits(x: T.Any) -> Bits:  #186 (line in Coconut source)
        """
    bits :: HasBits a => a -> Bits
    -- of a Bit, a number, an int, or anything with a __bits__ method
    """  #186 (line in Coconut source)

        _coconut_case_x_0 = x  #192 (line in Coconut source)
        if (isinstance)(_coconut_case_x_0, Bit):  #192 (line in Coconut source)
            return Bits([_coconut_case_x_0,])  #192 (line in Coconut source)
        _coconut_case_x_1 = x  #193 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__bits__"):  #193 (line in Coconut source)
            return method(_coconut_case_x_1, "__bits__")()  #193 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #194 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_2, int):  #194 (line in Coconut source)
            return Bits.__encode__(_coconut_case_x_2)  #194 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #195 (line in Coconut source)
        return noInstance("HasBits", _coconut_case_x_3)  #195 (line in Coconut source)


else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Bits'})  #186 (line in Coconut source)
    def bits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        """
    bits :: HasBits a => a -> Bits
    -- of a Bit, a number, an int, or anything with a __bits__ method
    """  #186 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_0:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_0 = True  #192 (line in Coconut source)
            if _coconut_match_check_0:  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)
                if (isinstance)(x, Bit):  #192 (line in Coconut source)

                    return Bits([x,])  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_0 = False  #192 (line in Coconut source)

        if not _coconut_match_check_0:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_0 = True  #193 (line in Coconut source)
            if _coconut_match_check_0:  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  #193 (line in Coconut source)
                if (defines)(x, "__bits__"):  #193 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__bits__"))()  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_0 = False  #193 (line in Coconut source)

        if not _coconut_match_check_0:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #194 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_0 = True  #194 (line in Coconut source)
            if _coconut_match_check_0:  #194 (line in Coconut source)
                x = _coconut_match_set_name_x  #194 (line in Coconut source)
                if (_coconut.isinstance)(x, int):  #194 (line in Coconut source)

                    return _coconut_tail_call_of(Bits.__encode__)(x)  #194 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    _coconut_match_check_0 = False  #194 (line in Coconut source)

        if not _coconut_match_check_0:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #195 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #195 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_match_check_0:  #195 (line in Coconut source)
                x = _coconut_match_set_name_x  #195 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasBits", x)  #195 (line in Coconut source)



        if _coconut_match_check_0 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bits', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




def unbits(x: T.Any) -> _coconut.typing.Sequence[Bit]:  #198 (line in Coconut source)
    """The bits of a number, from the lowest one."""  #199 (line in Coconut source)
    return bits(x).getBits  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unbits)  #198 (line in Coconut source)


def halfAdder(x: Bit, y: Bit) -> (_coconut.typing.Tuple[Bit, Bit]):  #203 (line in Coconut source)
    """
    halfAdder :: Bit -> Bit -> (Bit, Bit)
    -- the sum and the carry
    """  #207 (line in Coconut source)
    return (x ^ y, x & y)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(halfAdder)  #203 (line in Coconut source)


def fullAdder(x: Bit, y: Bit, z: Bit) -> (_coconut.typing.Tuple[Bit, Bit]):  #211 (line in Coconut source)
    """
    fullAdder :: Bit -> Bit -> Bit -> (Bit, Bit)
    -- the sum and the carry
    """  #215 (line in Coconut source)
    _coconut_where_partial_0, _coconut_where_carry1_0 = halfAdder(x, y)  #217 (line in Coconut source)
    _coconut_where_total_0, _coconut_where_carry2_0 = halfAdder(_coconut_where_partial_0, z)  #218 (line in Coconut source)


    return (_coconut_where_total_0, _coconut_where_carry1_0 | _coconut_where_carry2_0)  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullAdder)  #211 (line in Coconut source)


def addBits(carry: Bit, x: T.Any, y: T.Any) -> Bits:  #221 (line in Coconut source)
    """
    addBits :: (HasBits a, HasBits b) => Bit -> a -> b -> Bits
    -- a sum, with a bit carried into it
    """  #225 (line in Coconut source)
    _coconut_where_sums_0, _coconut_where_last_0 = reduce(_add_column, _aligned(unbits(x), unbits(y)), ([], carry))  #227 (line in Coconut source)


    return Bits([*_coconut_where_sums_0, _coconut_where_last_0])  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBits)  #221 (line in Coconut source)


def _add_column(above: (_coconut.typing.Tuple[T.List[Bit], Bit]), column: (_coconut.typing.Tuple[Bit, Bit])) -> (_coconut.typing.Tuple[T.List[Bit], Bit]):  #230 (line in Coconut source)
    _coconut_where_total_1, _coconut_where_carry_0 = fullAdder(*column, above[1])  #232 (line in Coconut source)


    return ([*above[0], _coconut_where_total_1], _coconut_where_carry_0)  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_column)  #230 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def sumBits(xs: _coconut.typing.Iterable[T.Any]) -> Bits:  #235 (line in Coconut source)
    """
    sumBits :: (Foldable t, HasBits a) => t a -> Bits
    -- a sum of any amount of numbers, two by two
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of((_sum))(  #240 (line in Coconut source)
        (list)(  #244 (line in Coconut source)
        (map)(bits,  #243 (line in Coconut source)
        (toList)(xs))))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumBits)  #235 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def _sum(xs: T.List[Bits]) -> Bits:  #249 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #251 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 0:  #251 (line in Coconut source)
            return Bits([])  #251 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #252 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 1:  #252 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #252 (line in Coconut source)
            return x  #252 (line in Coconut source)
        return _sum([  #253 (line in Coconut source)
            addBits(false, *pair) if len(pair) == 2 else pair[0] for pair in groupsof(2, xs)])  #254 (line in Coconut source)


else:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.List[Bits]', "return": 'Bits'})  #249 (line in Coconut source)
    def _sum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)

        while True:  #249 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #249 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
            if not _coconut_match_check_1:  #251 (line in Coconut source)
                if not TYPE_CHECKING:  #251 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #251 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #251 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #251 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #251 (line in Coconut source)
                            if not _coconut_match_kwargs:  #251 (line in Coconut source)
                                _coconut_match_check_1 = True  #251 (line in Coconut source)
                    if _coconut_match_check_1:  #251 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #251 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)

                        return Bits([])  #251 (line in Coconut source)

            if not _coconut_match_check_1:  #252 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #252 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #252 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #252 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1):  #252 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #252 (line in Coconut source)
                            if not _coconut_match_kwargs:  #252 (line in Coconut source)
                                _coconut_match_check_1 = True  #252 (line in Coconut source)
                    if _coconut_match_check_1:  #252 (line in Coconut source)
                        x = _coconut_match_set_name_x  #252 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #252 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #252 (line in Coconut source)

                        return x  #252 (line in Coconut source)

            if not _coconut_match_check_1:  #253 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #253 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_1 = True  #253 (line in Coconut source)
                if _coconut_match_check_1:  #253 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #253 (line in Coconut source)

                    try:  #253 (line in Coconut source)
                        _coconut_tre_check_0 = _sum is _coconut_recursive_func_0  #253 (line in Coconut source)
                    except _coconut.NameError:  #253 (line in Coconut source)
                        _coconut_tre_check_0 = False  #253 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #253 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = ([  #253 (line in Coconut source)
                            addBits(false, *pair) if len(pair) == 2 else pair[0] for pair in groupsof(2, xs)],), {}  #254 (line in Coconut source)
                        continue  #253 (line in Coconut source)
                    else:  #253 (line in Coconut source)
                        return _coconut_tail_call_of(_sum)([  #253 (line in Coconut source)
                            addBits(false, *pair) if len(pair) == 2 else pair[0] for pair in groupsof(2, xs)])  #254 (line in Coconut source)




            if _coconut_match_check_1 is False:  #249 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _sum', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
            return None  #249 (line in Coconut source)

    _coconut_recursive_func_0 = _sum  #249 (line in Coconut source)



@_coconut_tco  #258 (line in Coconut source)
def sumBit(xs: _coconut.typing.Iterable[Bit]) -> Bits:  #258 (line in Coconut source)
    """
    sumBit :: Foldable t => t Bit -> Bits
    -- how many of xs are true. It uses fewer clauses than sumBits, since half of xs are what's
    -- carried into the additions
    """  #263 (line in Coconut source)
    _coconut_where_all__0 = list(toList(xs))  #265 (line in Coconut source)
    _coconut_where_half_0 = max(0, (len(_coconut_where_all__0) - 1) // 2)  #266 (line in Coconut source)


    return _coconut_tail_call_of(_merge)(list(map(bits, _coconut_where_all__0[_coconut_where_half_0:])), _coconut_where_all__0[:_coconut_where_half_0])  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumBit)  #258 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _merge(xs: T.List[Bits], spare: T.List[Bit]) -> Bits:  #269 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #271 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 0:  #271 (line in Coconut source)
            return Bits([])  #271 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #272 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 1:  #272 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #272 (line in Coconut source)
            return x  #272 (line in Coconut source)
        _coconut_where_pairs_0 = (list)(groupsof(2, xs))  #282 (line in Coconut source)


        return (  #273 (line in Coconut source)
            _merge([  #274 (line in Coconut source)
                    addBits(carry, *pair) if len(pair) == 2 else pair[0]  #276 (line in Coconut source)
                    for pair, carry in zip(_coconut_where_pairs_0, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: spare), lambda: repeat(false)))))],  #277 (line in Coconut source)
                spare[len(xs) // 2:]))  #279 (line in Coconut source)

else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('0 xs, spare', {"xs": 'T.List[Bits]', "spare": 'T.List[Bit]', "return": 'Bits'})  #269 (line in Coconut source)
    def _merge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        if not _coconut_match_check_2:  #271 (line in Coconut source)
            if not TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #271 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #271 (line in Coconut source)
                if _coconut_match_args_len == 2:  #271 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #271 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_2 = True  #271 (line in Coconut source)
                if _coconut_match_check_2:  #271 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #271 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #271 (line in Coconut source)

                    return Bits([])  #271 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #272 (line in Coconut source)
                if _coconut_match_args_len == 2:  #272 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #272 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1):  #272 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_2 = True  #272 (line in Coconut source)
                if _coconut_match_check_2:  #272 (line in Coconut source)
                    x = _coconut_match_set_name_x  #272 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #272 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)

                    return x  #272 (line in Coconut source)

        if not _coconut_match_check_2:  #273 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("spare" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #273 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("spare")  #273 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_10  #273 (line in Coconut source)
                _coconut_match_set_name_spare = _coconut_match_temp_11  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_2 = True  #273 (line in Coconut source)
            if _coconut_match_check_2:  #273 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #273 (line in Coconut source)
                spare = _coconut_match_set_name_spare  #273 (line in Coconut source)

                _coconut_where_pairs_0 = (list)(groupsof(2, xs))  #282 (line in Coconut source)


                return _coconut_tail_call_of(_merge)([  #274 (line in Coconut source)
                            addBits(carry, *pair) if len(pair) == 2 else pair[0]  #276 (line in Coconut source)
                            for pair, carry in zip(_coconut_where_pairs_0, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: spare), lambda: repeat(false)))))],  #277 (line in Coconut source)
                        spare[len(xs) // 2:])  #279 (line in Coconut source)


        if _coconut_match_check_2 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge', _coconut_match_args, _coconut_match_kwargs)  #269 (line in Coconut source)




@_coconut_tco  #285 (line in Coconut source)
def _times(x: Bits, y: Bits) -> Bits:  #285 (line in Coconut source)
    return _coconut_tail_call_of(sumBits)([  #285 (line in Coconut source)
        Bits([*([false,] * n), *(bit & other for other in y.getBits)])  #286 (line in Coconut source)
        for n, bit in enumerate(x.getBits)])  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #285 (line in Coconut source)


def fullSubtract(borrow: Bit, x: Bit, y: Bit) -> (_coconut.typing.Tuple[Bit, Bit]):  #291 (line in Coconut source)
    """
    fullSubtract :: Bit -> Bit -> Bit -> (Bit, Bit)
    -- a difference and what's borrowed from the next bit
    """  #295 (line in Coconut source)
    return (x ^ y ^ borrow, (x & y & borrow) | (~x & y) | (~x & borrow))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullSubtract)  #291 (line in Coconut source)


def subBits(x: T.Any, y: T.Any) -> Bits:  #299 (line in Coconut source)
    """
    subBits :: (HasBits a, HasBits b) => a -> b -> Bits
    -- a difference, or 0 if it would be negative
    """  #303 (line in Coconut source)
    _coconut_where_differences_0, _coconut_where_last_1 = reduce(  #305 (line in Coconut source)
        _subtract_column, _aligned(unbits(x), unbits(y)), ([], false))  #306 (line in Coconut source)


    return Bits([~_coconut_where_last_1 & bit for bit in _coconut_where_differences_0])  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(subBits)  #299 (line in Coconut source)


def _subtract_column(  #310 (line in Coconut source)
    above: (_coconut.typing.Tuple[T.List[Bit], Bit]),  #311 (line in Coconut source)
    column: (_coconut.typing.Tuple[Bit, Bit])) -> (  #312 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Bit], Bit]):  #313 (line in Coconut source)
    _coconut_where_difference_0, _coconut_where_borrow_0 = fullSubtract(above[1], *column)  #315 (line in Coconut source)


    return ([*above[0], _coconut_where_difference_0], _coconut_where_borrow_0)  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subtract_column)  #310 (line in Coconut source)


def isOdd(x: T.Any) -> Bit:  #318 (line in Coconut source)
    """
    isOdd :: HasBits b => b -> Bit
    """  #321 (line in Coconut source)
    return next(iter(unbits(x)), false)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOdd)  #318 (line in Coconut source)


def isEven(x: T.Any) -> Bit:  #325 (line in Coconut source)
    """
    isEven :: HasBits b => b -> Bit
    """  #328 (line in Coconut source)
    return ~isOdd(x)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEven)  #325 (line in Coconut source)


__all__ = [  #332 (line in Coconut source)
    "Number",  #333 (line in Coconut source)
    "Bits",  #334 (line in Coconut source)
    "Word",  #335 (line in Coconut source)
    "Bit1",  #336 (line in Coconut source)
    "Bit2",  #337 (line in Coconut source)
    "Bit3",  #338 (line in Coconut source)
    "Bit4",  #339 (line in Coconut source)
    "Bit5",  #340 (line in Coconut source)
    "Bit6",  #341 (line in Coconut source)
    "Bit7",  #342 (line in Coconut source)
    "Bit8",  #343 (line in Coconut source)
    "bits",  #344 (line in Coconut source)
    "unbits",  #345 (line in Coconut source)
    "halfAdder",  #346 (line in Coconut source)
    "fullAdder",  #347 (line in Coconut source)
    "addBits",  #348 (line in Coconut source)
    "sumBits",  #349 (line in Coconut source)
    "sumBit",  #350 (line in Coconut source)
    "fullSubtract",  #351 (line in Coconut source)
    "subBits",  #352 (line in Coconut source)
    "isOdd",  #353 (line in Coconut source)
    "isEven"]  #354 (line in Coconut source)
