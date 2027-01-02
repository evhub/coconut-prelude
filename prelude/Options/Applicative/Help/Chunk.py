#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x766f30e7

# Compiled with Coconut version 3.4.0-post_dev144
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
from prelude.Options.Applicative.Help.Pretty import above  #20 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import softly  #20 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('unChunk',)  #23 (line in Coconut source)
        def __new__(cls, unChunk: 'Maybe[_coconut_typevar_A_0]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def unChunk(self) -> 'Maybe[_coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.NamedTuple("Chunk", [("unChunk", 'Maybe[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Chunk(_coconut_data_fields_Chunk[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    newtype Chunk a = Chunk { unChunk :: Maybe a }
    -- the free monoid on a semigroup: <> is that of what's inside
    """  #27 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('unChunk',)  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        unChunk: Maybe[_coconut_typevar_A_0]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unChunk,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #23 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #23 (line in Coconut source)
        __iter_getitem__ = None  #23 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Chunk[_coconut_typevar_B_0]:  #29 (line in Coconut source)
        _coconut_case_match_to_0 = self.unChunk  #30 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        if TYPE_CHECKING:  #31 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #31 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #31 (line in Coconut source)
            x = _coconut.unmatched  #31 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #31 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #31 (line in Coconut source)
                _coconut_case_match_check_0 = True  #31 (line in Coconut source)
        if _coconut_case_match_check_0:  #31 (line in Coconut source)
            x = _coconut_match_set_name_x  #31 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #31 (line in Coconut source)
            return Chunk(Just(func(x)))  #31 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #32 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #32 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #32 (line in Coconut source)
                return Chunk(nothing)  #32 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #30 (line in Coconut source)
                    _coconut.match_already_handled()  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #30 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #30 (line in Coconut source)

        raise _coconut_MatchError('match self.unChunk:', _coconut_case_match_to_0)  #30 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    def __pure__(x: T.Any) -> Chunk:  #35 (line in Coconut source)
        return Chunk(Just(x))  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Chunk[_coconut_typevar_B_1]]) -> Chunk[_coconut_typevar_B_1]:  #37 (line in Coconut source)
        _coconut_case_match_to_1 = self.unChunk  #38 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #39 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #39 (line in Coconut source)
            x = _coconut.unmatched  #39 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #39 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #39 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #39 (line in Coconut source)
                _coconut_case_match_check_1 = True  #39 (line in Coconut source)
        if _coconut_case_match_check_1:  #39 (line in Coconut source)
            x = _coconut_match_set_name_x  #39 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #39 (line in Coconut source)
            return _coconut_tail_call_of(func)(x)  #39 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #40 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #40 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #40 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #40 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #40 (line in Coconut source)
                return Chunk(nothing)  #40 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #38 (line in Coconut source)
                    _coconut.match_already_handled()  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #38 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #38 (line in Coconut source)

        raise _coconut_MatchError('match self.unChunk:', _coconut_case_match_to_1)  #38 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __empty__() -> Chunk:  #43 (line in Coconut source)
        return Chunk(nothing)  #43 (line in Coconut source)


    def __alt__(  #45 (line in Coconut source)
        self, other: Chunk[_coconut_typevar_B_2]) -> Chunk[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #46 (line in Coconut source)
        return (other if isEmpty(self) else self)  #46 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __mappend__(self, other: Chunk[T.Any]) -> Chunk[T.Any]:  #49 (line in Coconut source)
        return _coconut_tail_call_of(chunked)(  #49 (line in Coconut source)
            mappend, self, other)  #50 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __mempty__() -> Chunk:  #54 (line in Coconut source)
        return Chunk(nothing)  #54 (line in Coconut source)


    #: the Chunk with nothing in it

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unChunk',))  #54 (line in Coconut source)

noChunk: Chunk[T.Any] = Chunk(nothing)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    def chunked(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: Chunk[T.Any], y: Chunk[T.Any]) -> Chunk[T.Any]:  #61 (line in Coconut source)
        """
    chunked :: (a -> a -> a) -> Chunk a -> Chunk a -> Chunk a
    -- both of two Chunks joined by a function, or whichever isn't empty
    """  #61 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #61 (line in Coconut source)
            if _coconut.isinstance(x, Chunk):  #61 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = x[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #61 (line in Coconut source)
                    pass  #61 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #61 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #61 (line in Coconut source)
                    if _coconut.isinstance(y, Chunk):  #61 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = y[0]  #61 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #61 (line in Coconut source)
                            pass  #61 (line in Coconut source)
                        else:  #61 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #61 (line in Coconut source)
                    else:  #61 (line in Coconut source)
                        _coconut.match_must_be_total(y)  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #61 (line in Coconut source)
                    if _coconut.isinstance(y, Chunk):  #61 (line in Coconut source)
                        _coconut_exhaustiveness_field_2 = y[0]  #61 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #61 (line in Coconut source)
                            pass  #61 (line in Coconut source)
                        else:  #61 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #61 (line in Coconut source)
                    else:  #61 (line in Coconut source)
                        _coconut.match_must_be_total(y)  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                _coconut.match_unhandled(x)  #61 (line in Coconut source)
                if _coconut.isinstance(y, Chunk):  #61 (line in Coconut source)
                    _coconut_exhaustiveness_field_3 = y[0]  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #61 (line in Coconut source)
                        pass  #61 (line in Coconut source)
                    else:  #61 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #61 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #67 (line in Coconut source)
        if _coconut.isinstance(x, Chunk) and _coconut.is_instance(x.unChunk, _coconut_case_instance_0) and _coconut.bool():  #67 (line in Coconut source)
            return y  #67 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #68 (line in Coconut source)
        if _coconut.isinstance(y, Chunk) and _coconut.is_instance(y.unChunk, _coconut_case_instance_1) and _coconut.bool():  #68 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #68 (line in Coconut source)
            return _coconut_case_x_0  #68 (line in Coconut source)
        _coconut_case_item_0 = x  #69 (line in Coconut source)
        _coconut_case_item_1 = y  #69 (line in Coconut source)
        if _coconut.bool():  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Chunk)  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0.unChunk, Just)  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Chunk)  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1.unChunk, Just)  #69 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0.unChunk))[0]  #69 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1.unChunk))[0]  #69 (line in Coconut source)
            return Chunk(Just(func(_coconut_case_x_1, _coconut_case_y_0)))  #69 (line in Coconut source)


        raise _coconut.NotImplementedError  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_match_params('0 func, x, y', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'Chunk[T.Any]', "y": 'Chunk[T.Any]', "return": 'Chunk[T.Any]'})  #61 (line in Coconut source)
    def chunked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
        """
    chunked :: (a -> a -> a) -> Chunk a -> Chunk a -> Chunk a
    -- both of two Chunks joined by a function, or whichever isn't empty
    """  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #67 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Chunk):  #67 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, Chunk, 'Chunk', 1)  #67 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #67 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #67 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #67 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #67 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #67 (line in Coconut source)
                                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                    _coconut_match_check_0 = True  #67 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #67 (line in Coconut source)
                                _coconut_match_check_0 = None  #67 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_7, Nothing, 'Nothing', 0, ())  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                y = _coconut_match_set_name_y  #67 (line in Coconut source)

                return y  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #68 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Chunk):  #68 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Chunk, 'Chunk', 1)  #68 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #68 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #68 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #68 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #68 (line in Coconut source)
                                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                    _coconut_match_check_0 = True  #68 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #68 (line in Coconut source)
                                _coconut_match_check_0 = None  #68 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_11, Nothing, 'Nothing', 0, ())  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                return x  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #69 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #69 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #69 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #69 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_13, Chunk)) and (_coconut.isinstance(_coconut_match_temp_14, Chunk)):  #69 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Chunk, 'Chunk', 1)  #69 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, Chunk, 'Chunk', 1)  #69 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #69 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15[0]  #69 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16[0]  #69 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_18, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #69 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                            if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #69 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_19[0]  #69 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_20[0]  #69 (line in Coconut source)
                                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                    _coconut_match_check_0 = True  #69 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #69 (line in Coconut source)
                                _coconut_match_check_0 = None  #69 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                func = _coconut_match_set_name_func  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)
                y = _coconut_match_set_name_y  #69 (line in Coconut source)

                return Chunk(Just(func(x, y)))  #69 (line in Coconut source)



        if not _coconut_match_check_0:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def chunked', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #61 (line in Coconut source)




def listToChunk(xs: _coconut.typing.Iterable[T.Any]) -> Chunk[T.Any]:  #72 (line in Coconut source)
    """
    listToChunk :: Semigroup a => [a] -> Chunk a
    """  #75 (line in Coconut source)
    return reduce(_coconut_partial(chunked, mappend), map(lambda x: Chunk(Just(x)), xs), noChunk)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToChunk)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def extractChunk(chunk: Chunk[Doc]) -> Doc:  #79 (line in Coconut source)
    """
    extractChunk :: Chunk Doc -> Doc
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(emptyDoc, chunk.unChunk)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractChunk)  #79 (line in Coconut source)


def isEmpty(chunk: Chunk[T.Any]) -> bool:  #86 (line in Coconut source)
    """
    isEmpty :: Chunk a -> Bool
    """  #89 (line in Coconut source)
    return not (isinstance)(chunk.unChunk, Just)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #86 (line in Coconut source)


def stringChunk(text: str) -> Chunk[Doc]:  #93 (line in Coconut source)
    """
    stringChunk :: String -> Chunk Doc
    """  #96 (line in Coconut source)
    return Chunk(Just(pretty(text)) if text else nothing)  #97 (line in Coconut source)



#: (<<+>>) :: Chunk Doc -> Chunk Doc -> Chunk Doc
#: -- with a space in between, if neither is empty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringChunk)  #93 (line in Coconut source)


_coconut_op_U3c_U3c_U2b_U3e_U3e = _coconut_partial(chunked, (_coconut_op_U3c_U2b_U3e))  #105 (line in Coconut source)

#: (<</>>) :: Chunk Doc -> Chunk Doc -> Chunk Doc
#: -- with a space or a line break in between, if neither is empty
_coconut_op_U3c_U3c_U2f_U3e_U3e = _coconut_partial(chunked, softly)  #109 (line in Coconut source)


def vcatChunks(chunks: _coconut.typing.Iterable[Chunk[Doc]]) -> Chunk[Doc]:  #112 (line in Coconut source)
    """
    vcatChunks :: [Chunk Doc] -> Chunk Doc
    """  #115 (line in Coconut source)
    return reduce(_coconut_partial(chunked, above), chunks, noChunk)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcatChunks)  #112 (line in Coconut source)


def vsepChunks(chunks: _coconut.typing.Iterable[Chunk[Doc]]) -> Chunk[Doc]:  #119 (line in Coconut source)
    """
    vsepChunks :: [Chunk Doc] -> Chunk Doc
    -- with empty lines in between
    """  #123 (line in Coconut source)
    return reduce(_coconut_lambda_partial(chunked, lambda x, y: (above)((above)(x, emptyDoc), y)), chunks, noChunk)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsepChunks)  #119 (line in Coconut source)


def paragraph(text: str) -> Chunk[Doc]:  #127 (line in Coconut source)
    """
    paragraph :: String -> Chunk Doc
    -- text that's wrapped to the width of the page
    """  #131 (line in Coconut source)
    return reduce((_coconut_op_U3c_U3c_U2f_U3e_U3e), map(stringChunk, text.split()), noChunk)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paragraph)  #127 (line in Coconut source)


def tabulate(size: int, table: _coconut.typing.Iterable[(_coconut.typing.Tuple[Doc, Doc])]) -> Chunk[Doc]:  #135 (line in Coconut source)
    """
    tabulate :: Int -> [(Doc, Doc)] -> Chunk Doc
    -- two columns, the first of which is size wide
    """  #139 (line in Coconut source)
    _coconut_where_rows_0 = [indent(2, (_coconut_op_U3c_U2b_U3e)(fillBreak(size, key), val)) for key, val in table]  #141 (line in Coconut source)


    return Chunk(Just(vcat(_coconut_where_rows_0)) if _coconut_where_rows_0 else nothing)  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #135 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "Chunk",  #145 (line in Coconut source)
    "noChunk",  #146 (line in Coconut source)
    "chunked",  #147 (line in Coconut source)
    "listToChunk",  #148 (line in Coconut source)
    "extractChunk",  #149 (line in Coconut source)
    "isEmpty",  #150 (line in Coconut source)
    "stringChunk", "_coconut_op_U3c_U3c_U2b_U3e_U3e", "_coconut_op_U3c_U3c_U2f_U3e_U3e",  #151 (line in Coconut source)
    "vcatChunks",  #154 (line in Coconut source)
    "vsepChunks",  #155 (line in Coconut source)
    "paragraph",  #156 (line in Coconut source)
    "tabulate"]  #157 (line in Coconut source)
