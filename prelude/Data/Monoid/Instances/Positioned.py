#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7d9a8477

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Monoid/Instances/Positioned.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Instances.Positioned: monoids whose values know where they came from (from
the monoid-subclasses package), so that whatever a parser or a function from
Data.Monoid.Factorial or Textual splits one into still does:
    first, second = split((. == "\\n"), fromText(LinePositioned, "some\\ntext"))
    (line(second), column(second), extract(second)) == (1, 1, "text")

OffsetPositioned counts factors, and LinePositioned lines and columns too, for a
TextualMonoid. Two values are equal if what's in them is, wherever it's from.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import Mempty  #14 (line in Coconut source)
from prelude.base.classes import asTypeOf  #14 (line in Coconut source)
from prelude.base.classes import mappend  #14 (line in Coconut source)
from prelude.base.classes import mconcat  #14 (line in Coconut source)
from prelude.base.classes import mempty  #14 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.Data.Monoid.Internal import _slice  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import _slices  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import commonPrefix  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import commonSuffix  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import factors  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import length  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import null  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import stripPrefix  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Internal import stripSuffix  # NOQA (it's for these modules)  # NOQA (it's for these modules)  #17 (line in Coconut source)
from prelude.Data.Monoid.Textual import characterPrefix  #28 (line in Coconut source)
from prelude.Data.Monoid.Textual import fromText  #28 (line in Coconut source)
from prelude.Data.Monoid.Textual import singleton  #28 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #31 (line in Coconut source)
class Positioned(_coconut.typing.Generic[_coconut_typevar_M_0]):  #31 (line in Coconut source)
    """
    class Positioned p
    -- what OffsetPositioned and LinePositioned share: values with a position, where the
    --  first field is how many factors came before, and the last is what's there
    """  #36 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def _with(self, content: T.Any) -> T.Any:  #39 (line in Coconut source)
        """Something else in the same place."""  #40 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*tuple(self)[:-1], content)  # type: ignore  #41 (line in Coconut source)


    def _after(self, before: T.Any, content: T.Any) -> T.Any:  #43 (line in Coconut source)
        """Something in the place after something that's in this one."""  #44 (line in Coconut source)
        raise NotImplementedError  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __null__(self) -> bool:  #47 (line in Coconut source)
        return _coconut_tail_call_of(null)(extract(self))  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __length__(self) -> int:  #49 (line in Coconut source)
        return _coconut_tail_call_of(length)(extract(self))  #49 (line in Coconut source)


    def _places(self) -> T.List[T.Any]:  #51 (line in Coconut source)
        """The places of each factor, and of what would be after the last."""  #52 (line in Coconut source)
        return (list)(scan(lambda at, part: at._after(part, None), factors(extract(self)), self))  #53 (line in Coconut source)


    def __factors__(self) -> T.List[T.Any]:  #55 (line in Coconut source)
        return [at._with(part) for at, part in zip(self._places(), factors(extract(self)))]  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __slice__(self, i: int, j: _coconut.typing.Optional[int]) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of(self._after)(_slice(0, i, extract(self)), _slice(i, j, extract(self)))  #59 (line in Coconut source)


    def __slices__(self, bounds: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, _coconut.typing.Optional[int]])]) -> T.List[T.Any]:  #61 (line in Coconut source)
        _coconut_where_pairs_0 = list(bounds)  #66 (line in Coconut source)
        _coconut_where_places_0 = self._places()  #67 (line in Coconut source)

        return [  #62 (line in Coconut source)
            _coconut_where_places_0[i]._with(content)  #63 (line in Coconut source)
            for (i, _), content in zip(_coconut_where_pairs_0, _slices(_coconut_where_pairs_0, extract(self)))]  #64 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __joined__(self, parts: _coconut.typing.Iterable[T.Any]) -> T.Any:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((asTypeOf)(mconcat(map(extract, parts)), extract(self)))  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __stripPrefix__(self, x: T.Any) -> Maybe[T.Any]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(stripPrefix(extract(self), extract(x)).__fmap__)(_coconut_partial(x._after, extract(self)))  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __stripSuffix__(self, x: T.Any) -> Maybe[T.Any]:  #75 (line in Coconut source)
        return _coconut_tail_call_of(stripSuffix(extract(self), extract(x)).__fmap__)(x._with)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __commonPrefix__(self, y: T.Any) -> T.Any:  #78 (line in Coconut source)
        return _coconut_tail_call_of(min(self, y, key=position)._with)(commonPrefix(extract(self), extract(y)))  #79 (line in Coconut source)


    def __commonSuffix__(self, y: T.Any) -> T.Any:  #81 (line in Coconut source)
        _coconut_where_suffix_0 = commonSuffix(extract(self), extract(y))  #83 (line in Coconut source)

        return min((_ending(_coconut_where_suffix_0, x) for x in (self, y)), key=position)  #82 (line in Coconut source)


    @_coconut_tco  # type: ignore  #85 (line in Coconut source)
    def __singleton__(self, c: str) -> T.Any:  # type: ignore  #85 (line in Coconut source)
        return _coconut_tail_call_of(type(self).__pure__)(singleton(_text_in(self), c))  # type: ignore  #85 (line in Coconut source)


    @_coconut_tco  # type: ignore  #89 (line in Coconut source)
    def __fromText__(self, text: str) -> T.Any:  # type: ignore  #89 (line in Coconut source)
        return _coconut_tail_call_of(type(self).__pure__)(fromText(_text_in(self), text))  # type: ignore  #89 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __characterPrefix__(self) -> Maybe[str]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(characterPrefix)(extract(self))  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_M_0], T.Any]) -> T.Any:  #95 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(func(extract(self)))  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __ap__(self, other: T.Any) -> T.Any:  #97 (line in Coconut source)
        return _coconut_tail_call_of(other._with)(  #97 (line in Coconut source)
            T.cast(T.Any, extract(self))(extract(other)))  #98 (line in Coconut source)


    def _where(self) -> _coconut.typing.Optional[str]:  #101 (line in Coconut source)
        """What show says about the place, unless it's the start."""  #102 (line in Coconut source)
        raise NotImplementedError  #103 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #105 (line in Coconut source)
        _coconut_where_place_0 = self._where()  #109 (line in Coconut source)


        return lambda s: ("" if _coconut_where_place_0 is None else _coconut_where_place_0 + ": ") + showsPrec(d, extract(self))(  #106 (line in Coconut source)
            s)  #107 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #109 (line in Coconut source)

_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #112 (line in Coconut source)

def extract(p: Positioned[_coconut_typevar_M_1]) -> _coconut_typevar_M_1:  #112 (line in Coconut source)
    """
    extract :: Positioned p => p a -> a
    -- what's in the place
    """  #116 (line in Coconut source)
    return T.cast(T.Any, p)[-1]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #112 (line in Coconut source)


def position(p: Positioned[T.Any]) -> int:  #120 (line in Coconut source)
    """
    position :: Positioned p => p a -> Int
    -- how many factors came before
    """  #124 (line in Coconut source)
    return T.cast(T.Any, p)[0]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(position)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _text_in(p: Positioned[T.Any]) -> T.Any:  #128 (line in Coconut source)
    """What's in a place, or a str if it isn't known what that is."""  #129 (line in Coconut source)
    if (isinstance)(extract(p), Mempty):  #130 (line in Coconut source)
        return ""  #130 (line in Coconut source)
    return _coconut_tail_call_of(extract)(p)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_in)  #128 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _ending(suffix: T.Any, x: T.Any) -> T.Any:  #133 (line in Coconut source)
    """A suffix of what's in x, in the place where it is."""  #134 (line in Coconut source)
    _coconut_case_match_to_0 = stripSuffix(suffix, extract(x))  #135 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_match_set_name_before = _coconut.unmatched  #136 (line in Coconut source)
        before = _coconut.unmatched  #136 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #136 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #136 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_match_temp_0[0]  #136 (line in Coconut source)
            _coconut_case_match_check_0 = True  #136 (line in Coconut source)
    if _coconut_case_match_check_0:  #136 (line in Coconut source)
        before = _coconut_match_set_name_before  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
        return _coconut_tail_call_of(x._after)(before, suffix)  #136 (line in Coconut source)
    return _coconut_tail_call_of(x._with)(suffix)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #133 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #161 (line in Coconut source)
if TYPE_CHECKING:  #141 (line in Coconut source)
    class _coconut_data_fields_OffsetPositioned(_coconut.data_own.lt, _coconut.typing.Tuple['int', '_coconut_typevar_M_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_2]):  #141 (line in Coconut source)
        __match_args__ = ('offset', 'extractOffset')  #141 (line in Coconut source)
        def __new__(cls, offset: 'int', extractOffset: '_coconut_typevar_M_2'):  #141 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #141 (line in Coconut source)
        @_coconut.property  #141 (line in Coconut source)
        def offset(self) -> 'int':  #141 (line in Coconut source)
            raise _coconut.NotImplementedError()  #141 (line in Coconut source)
        @_coconut.property  #141 (line in Coconut source)
        def extractOffset(self) -> '_coconut_typevar_M_2':  #141 (line in Coconut source)
            raise _coconut.NotImplementedError()  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    class _coconut_data_fields_OffsetPositioned(_coconut.NamedTuple("OffsetPositioned", [("offset", 'int'), ("extractOffset", '_coconut_typevar_M_2')]), _coconut.typing.Generic[_coconut_typevar_M_2]):  #141 (line in Coconut source)
        __slots__ = ()  #141 (line in Coconut source)
@derive_data_methods  #140 (line in Coconut source)
class OffsetPositioned(_coconut_data_fields_OffsetPositioned[_coconut_typevar_M_2], Positioned[_coconut_typevar_M_2], _coconut.typing.Generic[_coconut_typevar_M_2]):  #141 (line in Coconut source)
    """
    data OffsetPositioned m = OffsetPositioned {offset :: Int, extractOffset :: m}
    -- with how many factors came before
    """  #145 (line in Coconut source)

    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('offset', 'extractOffset')  #141 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #141 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #141 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        offset: int  #141 (line in Coconut source)
        extractOffset: _coconut_typevar_M_2  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, extractOffset,) = _coconut.data_field_getters(2)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #141 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #141 (line in Coconut source)
        __iter_getitem__ = None  #141 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #147 (line in Coconut source)
        return (isinstance)(other, OffsetPositioned) and self.extractOffset == other.extractOffset  # type: ignore  #148 (line in Coconut source)


    def __hash__(self) -> int:  #150 (line in Coconut source)
        return hash(self.extractOffset)  #150 (line in Coconut source)


    def __lt__(self, other: OffsetPositioned[T.Any]) -> bool:  #152 (line in Coconut source)
        return self.extractOffset < other.extractOffset  # type: ignore  #153 (line in Coconut source)


    @staticmethod  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def __pure__(x: T.Any) -> OffsetPositioned[T.Any]:  #156 (line in Coconut source)
        return _coconut_tail_call_of(OffsetPositioned)(0, x)  #156 (line in Coconut source)


    @staticmethod  #158 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def __mempty__() -> OffsetPositioned[T.Any]:  #159 (line in Coconut source)
        return _coconut_tail_call_of(OffsetPositioned)(0, mempty)  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __mappend__(self, other: OffsetPositioned[_coconut_typevar_B_0]) -> OffsetPositioned[_coconut.Union[_coconut_typevar_M_2, _coconut_typevar_B_0]]:  #161 (line in Coconut source)
        return _coconut_tail_call_of(OffsetPositioned)((  #162 (line in Coconut source)
                self.offset  #164 (line in Coconut source)
                if self.offset != 0 or other.offset == 0  #165 (line in Coconut source)
                else max(0, other.offset - length(self.extractOffset))),  #166 (line in Coconut source)
            mappend(self.extractOffset, other.extractOffset))  #168 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def _after(self, before: T.Any, content: T.Any) -> T.Any:  #171 (line in Coconut source)
        return _coconut_tail_call_of(OffsetPositioned)(self.offset + length(before), content)  #172 (line in Coconut source)


    def _where(self) -> _coconut.typing.Optional[str]:  #174 (line in Coconut source)
        return str(self.offset) if self.offset else None  #174 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'extractOffset'))  #174 (line in Coconut source)

_ZERO_WIDTH = "\u200b\u200c\u200d\ufeff"  #177 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #207 (line in Coconut source)
if TYPE_CHECKING:  #181 (line in Coconut source)
    class _coconut_data_fields_LinePositioned(_coconut.data_own.lt, _coconut.typing.Tuple['int', 'int', 'int', '_coconut_typevar_M_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_3]):  #181 (line in Coconut source)
        __match_args__ = ('fullOffset', 'line', 'lineStart', 'extractLines')  #181 (line in Coconut source)
        def __new__(cls,  #181 (line in Coconut source)
            fullOffset: 'int',  #182 (line in Coconut source)
            line: 'int',  #183 (line in Coconut source)
            lineStart: 'int',  #184 (line in Coconut source)
            extractLines: '_coconut_typevar_M_3'):  #185 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #181 (line in Coconut source)
        @_coconut.property  #181 (line in Coconut source)
        def fullOffset(self) -> 'int':  #181 (line in Coconut source)
            raise _coconut.NotImplementedError()  #181 (line in Coconut source)
        @_coconut.property  #181 (line in Coconut source)
        def line(self) -> 'int':  #181 (line in Coconut source)
            raise _coconut.NotImplementedError()  #181 (line in Coconut source)
        @_coconut.property  #181 (line in Coconut source)
        def lineStart(self) -> 'int':  #181 (line in Coconut source)
            raise _coconut.NotImplementedError()  #181 (line in Coconut source)
        @_coconut.property  #181 (line in Coconut source)
        def extractLines(self) -> '_coconut_typevar_M_3':  #181 (line in Coconut source)
            raise _coconut.NotImplementedError()  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    class _coconut_data_fields_LinePositioned(_coconut.NamedTuple("LinePositioned", [("fullOffset", 'int'), ("line", 'int'), ("lineStart", 'int'), ("extractLines", '_coconut_typevar_M_3')]), _coconut.typing.Generic[_coconut_typevar_M_3]):  #181 (line in Coconut source)
        __slots__ = ()  #181 (line in Coconut source)
@derive_data_methods  #180 (line in Coconut source)
class LinePositioned(_coconut_data_fields_LinePositioned[_coconut_typevar_M_3],  #181 (line in Coconut source)
    Positioned[_coconut_typevar_M_3], _coconut.typing.Generic[_coconut_typevar_M_3]):  #186 (line in Coconut source)
    """
    data LinePositioned m = LinePositioned {fullOffset, line, lineStart :: Int, extractLines :: m}
    -- with the line that something is in, counted from 0, and the offset of the character
    --  before the line's first
    """  #191 (line in Coconut source)

    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('fullOffset', 'line', 'lineStart', 'extractLines')  #181 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        fullOffset: int  #181 (line in Coconut source)
        line: int  #181 (line in Coconut source)
        lineStart: int  #181 (line in Coconut source)
        extractLines: _coconut_typevar_M_3  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fullOffset, line, lineStart, extractLines,) = _coconut.data_field_getters(4)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #181 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #181 (line in Coconut source)
        __iter_getitem__ = None  #181 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #193 (line in Coconut source)
        return (isinstance)(other, LinePositioned) and self.extractLines == other.extractLines  # type: ignore  #194 (line in Coconut source)


    def __hash__(self) -> int:  #196 (line in Coconut source)
        return hash(self.extractLines)  #196 (line in Coconut source)


    def __lt__(self, other: LinePositioned[T.Any]) -> bool:  #198 (line in Coconut source)
        return self.extractLines < other.extractLines  # type: ignore  #199 (line in Coconut source)


    @staticmethod  #201 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def __pure__(x: T.Any) -> LinePositioned[T.Any]:  #202 (line in Coconut source)
        return _coconut_tail_call_of(LinePositioned)(0, 0, -1, x)  #202 (line in Coconut source)


    @staticmethod  #204 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def __mempty__() -> LinePositioned[T.Any]:  #205 (line in Coconut source)
        return _coconut_tail_call_of(LinePositioned)(0, 0, -1, mempty)  #205 (line in Coconut source)


    @_coconut_tco  #207 (line in Coconut source)
    def __mappend__(self, other: LinePositioned[_coconut_typevar_B_1]) -> LinePositioned[_coconut.Union[_coconut_typevar_M_3, _coconut_typevar_B_1]]:  #207 (line in Coconut source)
        content = mappend(self.extractLines, other.extractLines)  #208 (line in Coconut source)
        if self.fullOffset != 0 or other.fullOffset == 0:  #209 (line in Coconut source)
            return _coconut_tail_call_of(self._with)(content)  #210 (line in Coconut source)
        # (only the second one's place is known, so go back from there)
        end = LinePositioned.__pure__(None)._after(self.extractLines, None)  #212 (line in Coconut source)
        offset = max(0, other.fullOffset - length(self.extractLines))  #213 (line in Coconut source)
        return _coconut_tail_call_of(LinePositioned)(  #214 (line in Coconut source)
            offset,  #215 (line in Coconut source)
            max(0, other.line - end.line),  #216 (line in Coconut source)
            offset - (column(other) - column(end) + 1),  #217 (line in Coconut source)
            content)  #218 (line in Coconut source)


    @_coconut_tco  #221 (line in Coconut source)
    def _after(self, before: T.Any, content: T.Any) -> T.Any:  #221 (line in Coconut source)
        _coconut_where_place_1 = reduce(  #223 (line in Coconut source)
            _moved,  #224 (line in Coconut source)
            map(characterPrefix, factors(before)),  #225 (line in Coconut source)
            (self.fullOffset, self.line, self.lineStart))  #226 (line in Coconut source)

        return _coconut_tail_call_of(LinePositioned)(*_coconut_where_place_1, content)  #222 (line in Coconut source)


    def _where(self) -> _coconut.typing.Optional[str]:  #229 (line in Coconut source)
        return None if (self.fullOffset, self.line, self.lineStart) == (0, 0, -1) else (  #230 (line in Coconut source)
            f"Line {self.line}, column {column(self)}")  #231 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fullOffset', 'line', 'lineStart', 'extractLines'))  #230 (line in Coconut source)

def _moved(place: (_coconut.typing.Tuple[int, int, int]), char: Maybe[str]) -> (_coconut.typing.Tuple[int, int, int]):  #235 (line in Coconut source)
    """An offset, line, and start of the line, after one more factor."""  #236 (line in Coconut source)
    offset, line_, start = place  #237 (line in Coconut source)
    _coconut_case_match_to_1 = char  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_sentinel  #239 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #239 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #239 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #239 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
            if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] == "\n"):  #239 (line in Coconut source)
                _coconut_case_match_check_1 = True  #239 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #239 (line in Coconut source)
        return (offset + 1, line_ + 1, offset)  #239 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #240 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #240 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #240 (line in Coconut source)
                if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] == "\f"):  #240 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #240 (line in Coconut source)
            return (offset + 1, line_ + 1, offset)  #240 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #241 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #241 (line in Coconut source)
            if TYPE_CHECKING:  #241 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #241 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #241 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #241 (line in Coconut source)
                if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "\r"):  #241 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #241 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #241 (line in Coconut source)
            return (offset + 1, line_, offset)  #241 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #242 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #242 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #242 (line in Coconut source)
                if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[0] == "\t"):  #242 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #242 (line in Coconut source)
            return (offset + 1, line_, start + (offset - start) % 8 - 8)  #242 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #243 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #243 (line in Coconut source)
            if TYPE_CHECKING:  #243 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #243 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #243 (line in Coconut source)
                c = _coconut.unmatched  #243 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #243 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #243 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #243 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_5[0]  #243 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_case_match_check_1:  #243 (line in Coconut source)
                c = _coconut_match_set_name_c  #243 (line in Coconut source)
            if _coconut_case_match_check_1 and not (c in _ZERO_WIDTH):  #243 (line in Coconut source)
                _coconut_case_match_check_1 = False  #243 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #243 (line in Coconut source)
            if TYPE_CHECKING:  #243 (line in Coconut source)
                assert c in _ZERO_WIDTH  #243 (line in Coconut source)
            return (offset + 1, line_, start + 1)  #243 (line in Coconut source)
    return (offset + 1, line_, start)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #235 (line in Coconut source)


line = ((lambda _coconut_obj: _coconut_obj.line) if TYPE_CHECKING else _coconut.operator.attrgetter("line"))  #247 (line in Coconut source)


def column(p: LinePositioned[T.Any]) -> int:  #250 (line in Coconut source)
    """
    column :: LinePositioned m -> Int
    -- counted from 1; a tab goes on to the next multiple of 8
    """  #254 (line in Coconut source)
    return p.fullOffset - p.lineStart  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #250 (line in Coconut source)


__all__ = [  #258 (line in Coconut source)
    "Positioned",  #259 (line in Coconut source)
    "OffsetPositioned",  #260 (line in Coconut source)
    "LinePositioned",  #261 (line in Coconut source)
    "extract",  #262 (line in Coconut source)
    "position",  #263 (line in Coconut source)
    "line",  #264 (line in Coconut source)
    "column"]  #265 (line in Coconut source)
