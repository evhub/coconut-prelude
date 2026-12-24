#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa037fb2a

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Options/Applicative/Help/Chunk.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Applicative.Help.Chunk: parts of a help text that may be left out,
along with the space around them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #10 (line in Coconut source)
from prelude.Prettyprinter import Doc  #11 (line in Coconut source)
from prelude.Prettyprinter import pretty  #11 (line in Coconut source)
from prelude.Prettyprinter import emptyDoc  #11 (line in Coconut source)
from prelude.Prettyprinter import vcat  #11 (line in Coconut source)
from prelude.Prettyprinter import indent  #11 (line in Coconut source)
from prelude.Prettyprinter import fillBreak  #11 (line in Coconut source)
from prelude.Prettyprinter import _coconut_op_U3c_U2b_U3e  #11 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import above  #12 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import softly  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
        __match_args__ = ('unChunk',)  #15 (line in Coconut source)
        def __new__(cls, unChunk: 'Maybe[_coconut_typevar_A_0]'):  #15 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def unChunk(self) -> 'Maybe[_coconut_typevar_A_0]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.typing.NamedTuple("Chunk", [("unChunk", 'Maybe[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class Chunk(_coconut_data_fields_Chunk[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
    """
    newtype Chunk a = Chunk { unChunk :: Maybe a }
    -- the free monoid on a semigroup: <> is that of what's inside
    """  #19 (line in Coconut source)

    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('unChunk',)  #15 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        unChunk: Maybe[_coconut_typevar_A_0]  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unChunk,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Chunk[_coconut_typevar_B_0]:  #21 (line in Coconut source)
        _coconut_case_match_to_0 = self.unChunk  #22 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
        if TYPE_CHECKING:  #23 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #23 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #23 (line in Coconut source)
            x = _coconut_sentinel  #23 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #23 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #23 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #23 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #23 (line in Coconut source)
                _coconut_case_match_check_0 = True  #23 (line in Coconut source)
        if _coconut_case_match_check_0:  #23 (line in Coconut source)
            x = _coconut_match_set_name_x  #23 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #23 (line in Coconut source)
            return Chunk(Just(func(x)))  #23 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #24 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #24 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #24 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #24 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #24 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #24 (line in Coconut source)
                return Chunk(nothing)  #24 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #22 (line in Coconut source)
            if TYPE_CHECKING:  #22 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #22 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #22 (line in Coconut source)
                    _coconut.match_already_handled()  #22 (line in Coconut source)
                else:  #22 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #22 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #22 (line in Coconut source)

        raise _coconut_MatchError('match self.unChunk:', _coconut_case_match_to_0)  #22 (line in Coconut source)


    @staticmethod  #26 (line in Coconut source)
    def __pure__(x: T.Any) -> Chunk:  #27 (line in Coconut source)
        return Chunk(Just(x))  #27 (line in Coconut source)


    @_coconut_tco  #29 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Chunk[_coconut_typevar_B_1]]) -> Chunk[_coconut_typevar_B_1]:  #29 (line in Coconut source)
        _coconut_case_match_to_1 = self.unChunk  #30 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #31 (line in Coconut source)
        if TYPE_CHECKING:  #31 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #31 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #31 (line in Coconut source)
            x = _coconut_sentinel  #31 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #31 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #31 (line in Coconut source)
                _coconut_case_match_check_1 = True  #31 (line in Coconut source)
        if _coconut_case_match_check_1:  #31 (line in Coconut source)
            x = _coconut_match_set_name_x  #31 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #31 (line in Coconut source)
            return _coconut_tail_call_of(func)(x)  #31 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #32 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #32 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #32 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #32 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #32 (line in Coconut source)
                return Chunk(nothing)  #32 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #30 (line in Coconut source)
                    _coconut.match_already_handled()  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #30 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #30 (line in Coconut source)

        raise _coconut_MatchError('match self.unChunk:', _coconut_case_match_to_1)  #30 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    def __empty__() -> Chunk:  #35 (line in Coconut source)
        return Chunk(nothing)  #35 (line in Coconut source)


    def __alt__(self, other: Chunk[_coconut_typevar_B_2]) -> Chunk[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #37 (line in Coconut source)
        return other if isEmpty(self) else self  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __mappend__(self, other: Chunk[T.Any]) -> Chunk[T.Any]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(chunked)(mappend, self, other)  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __mempty__() -> Chunk:  #42 (line in Coconut source)
        return Chunk(nothing)  #42 (line in Coconut source)


#: the Chunk with nothing in it

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unChunk',))  #42 (line in Coconut source)

noChunk: Chunk[T.Any] = Chunk(nothing)  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    def chunked(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: Chunk[T.Any], y: Chunk[T.Any]) -> Chunk[T.Any]:  #49 (line in Coconut source)
        """
    chunked :: (a -> a -> a) -> Chunk a -> Chunk a -> Chunk a
    -- both of two Chunks joined by a function, or whichever isn't empty
    """  #49 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #49 (line in Coconut source)
            if _coconut.isinstance(x, Chunk):  #49 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = x[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #49 (line in Coconut source)
                    pass  #49 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #49 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #49 (line in Coconut source)
                    if _coconut.isinstance(y, Chunk):  #49 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = y[0]  #49 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #49 (line in Coconut source)
                            pass  #49 (line in Coconut source)
                        else:  #49 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #49 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        _coconut.match_must_be_total(y)  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #49 (line in Coconut source)
                    if _coconut.isinstance(y, Chunk):  #49 (line in Coconut source)
                        _coconut_exhaustiveness_field_2 = y[0]  #49 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #49 (line in Coconut source)
                            pass  #49 (line in Coconut source)
                        else:  #49 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #49 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        _coconut.match_must_be_total(y)  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                _coconut.match_unhandled(x)  #49 (line in Coconut source)
                if _coconut.isinstance(y, Chunk):  #49 (line in Coconut source)
                    _coconut_exhaustiveness_field_3 = y[0]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #49 (line in Coconut source)
                        pass  #49 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #49 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.isinstance(x, Chunk) and _coconut.is_instance(x.unChunk, _coconut_case_instance_0) and _coconut.bool():  #55 (line in Coconut source)
            return y  #55 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.isinstance(y, Chunk) and _coconut.is_instance(y.unChunk, _coconut_case_instance_1) and _coconut.bool():  #56 (line in Coconut source)
            return x  #56 (line in Coconut source)
        _coconut_case_item_0 = x  #57 (line in Coconut source)
        _coconut_case_item_1 = y  #57 (line in Coconut source)
        if _coconut.bool():  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Chunk)  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0.unChunk, Just)  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Chunk)  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1.unChunk, Just)  #57 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Just)(_coconut_case_item_0.unChunk)[0]  #57 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Just)(_coconut_case_item_1.unChunk)[0]  #57 (line in Coconut source)
            return Chunk(Just(func(_coconut_case_x_0, _coconut_case_y_0)))  #57 (line in Coconut source)


        raise _coconut.NotImplementedError  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_match_params('0 func, x, y', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'Chunk[T.Any]', "y": 'Chunk[T.Any]', "return": 'Chunk[T.Any]'})  #49 (line in Coconut source)
    def chunked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """
    chunked :: (a -> a -> a) -> Chunk a -> Chunk a -> Chunk a
    -- both of two Chunks joined by a function, or whichever isn't empty
    """  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #55 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Chunk):  #55 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, Chunk, 'Chunk', 1)  #55 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #55 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #55 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #55 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Nothing):  #55 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #55 (line in Coconut source)
                                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                y = _coconut_match_set_name_y  #55 (line in Coconut source)

                return y  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #56 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #56 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Chunk):  #56 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Chunk, 'Chunk', 1)  #56 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #56 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #56 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Nothing):  #56 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #56 (line in Coconut source)
                                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)

                return x  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #57 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #57 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #57 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_13, Chunk)) and (_coconut.isinstance(_coconut_match_temp_14, Chunk)):  #57 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Chunk, 'Chunk', 1)  #57 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, Chunk, 'Chunk', 1)  #57 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #57 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15[0]  #57 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16[0]  #57 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_17, Just)) and (_coconut.isinstance(_coconut_match_temp_18, Just)):  #57 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                            if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #57 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_19[0]  #57 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_20[0]  #57 (line in Coconut source)
                                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                func = _coconut_match_set_name_func  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                y = _coconut_match_set_name_y  #57 (line in Coconut source)

                return Chunk(Just(func(x, y)))  #57 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def chunked:', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




def listToChunk(xs: _coconut.typing.Iterable[T.Any]) -> Chunk[T.Any]:  #60 (line in Coconut source)
    """
    listToChunk :: Semigroup a => [a] -> Chunk a
    """  #63 (line in Coconut source)
    return reduce(_coconut_partial(chunked, mappend), map(lambda x: Chunk(Just(x)), xs), noChunk)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToChunk)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def extractChunk(chunk: Chunk[Doc]) -> Doc:  #67 (line in Coconut source)
    """
    extractChunk :: Chunk Doc -> Doc
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(emptyDoc, chunk.unChunk)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractChunk)  #67 (line in Coconut source)


def isEmpty(chunk: Chunk[T.Any]) -> bool:  #74 (line in Coconut source)
    """
    isEmpty :: Chunk a -> Bool
    """  #77 (line in Coconut source)
    return not (isinstance)(chunk.unChunk, Just)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #74 (line in Coconut source)


def stringChunk(text: str) -> Chunk[Doc]:  #81 (line in Coconut source)
    """
    stringChunk :: String -> Chunk Doc
    """  #84 (line in Coconut source)
    return Chunk(Just(pretty(text)) if text else nothing)  #85 (line in Coconut source)



#: (<<+>>) :: Chunk Doc -> Chunk Doc -> Chunk Doc
#: -- with a space in between, if neither is empty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringChunk)  #81 (line in Coconut source)


_coconut_op_U3c_U3c_U2b_U3e_U3e = _coconut_partial(chunked, (_coconut_op_U3c_U2b_U3e))  #93 (line in Coconut source)

#: (<</>>) :: Chunk Doc -> Chunk Doc -> Chunk Doc
#: -- with a space or a line break in between, if neither is empty
_coconut_op_U3c_U3c_U2f_U3e_U3e = _coconut_partial(chunked, softly)  #97 (line in Coconut source)


def vcatChunks(chunks: _coconut.typing.Iterable[Chunk[Doc]]) -> Chunk[Doc]:  #100 (line in Coconut source)
    """
    vcatChunks :: [Chunk Doc] -> Chunk Doc
    """  #103 (line in Coconut source)
    return reduce(_coconut_partial(chunked, above), chunks, noChunk)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcatChunks)  #100 (line in Coconut source)


def vsepChunks(chunks: _coconut.typing.Iterable[Chunk[Doc]]) -> Chunk[Doc]:  #107 (line in Coconut source)
    """
    vsepChunks :: [Chunk Doc] -> Chunk Doc
    -- with empty lines in between
    """  #111 (line in Coconut source)
    return reduce(_coconut_lambda_partial(chunked, lambda x, y: (above)((above)(x, emptyDoc), y)), chunks, noChunk)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsepChunks)  #107 (line in Coconut source)


def paragraph(text: str) -> Chunk[Doc]:  #115 (line in Coconut source)
    """
    paragraph :: String -> Chunk Doc
    -- text that's wrapped to the width of the page
    """  #119 (line in Coconut source)
    return reduce((_coconut_op_U3c_U3c_U2f_U3e_U3e), map(stringChunk, text.split()), noChunk)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paragraph)  #115 (line in Coconut source)


def tabulate(size: int, table: _coconut.typing.Iterable[(_coconut.typing.Tuple[Doc, Doc])]) -> Chunk[Doc]:  #123 (line in Coconut source)
    """
    tabulate :: Int -> [(Doc, Doc)] -> Chunk Doc
    -- two columns, the first of which is size wide
    """  #127 (line in Coconut source)
    _coconut_where_rows_0 = [indent(2, (_coconut_op_U3c_U2b_U3e)(fillBreak(size, key), val)) for key, val in table]  #129 (line in Coconut source)


    return Chunk(Just(vcat(_coconut_where_rows_0)) if _coconut_where_rows_0 else nothing)  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #123 (line in Coconut source)


__all__ = [  #132 (line in Coconut source)
    "Chunk",  #133 (line in Coconut source)
    "noChunk",  #134 (line in Coconut source)
    "chunked",  #135 (line in Coconut source)
    "listToChunk",  #136 (line in Coconut source)
    "extractChunk",  #137 (line in Coconut source)
    "isEmpty",  #138 (line in Coconut source)
    "stringChunk", "_coconut_op_U3c_U3c_U2b_U3e_U3e", "_coconut_op_U3c_U3c_U2f_U3e_U3e",  #139 (line in Coconut source)
    "vcatChunks",  #142 (line in Coconut source)
    "vsepChunks",  #143 (line in Coconut source)
    "paragraph",  #144 (line in Coconut source)
    "tabulate"]  #145 (line in Coconut source)
