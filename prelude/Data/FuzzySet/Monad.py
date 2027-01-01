#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9fccf059

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/FuzzySet/Monad.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.FuzzySet.Monad: actions that change and search a fuzzy set (the fuzzyset package).

    @do
    async def search() -> FuzzySearch[Maybe[str]]:
        await addMany_(["Jamaica", "Japan", "Jordan"])
        return closestMatch("jamica")

    runDefaultFuzzySearch(search()) == Just("Jamaica")

They work in any monad whose state is a FuzzySet, and in transformers over it.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #18 (line in Coconut source)
from prelude.Control.Monad.State.Class import gets  #19 (line in Coconut source)
from prelude.Control.Monad.State.Class import state  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #21 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #21 (line in Coconut source)
from prelude.Data.FuzzySet import Simple as _Simple  #22 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import FuzzySet  #23 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_FuzzySearchT(_coconut.typing.Tuple['StateT[FuzzySet, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __match_args__ = ('getFuzzySearchT',)  #26 (line in Coconut source)
        def __new__(cls, getFuzzySearchT: 'StateT[FuzzySet, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def getFuzzySearchT(self) -> 'StateT[FuzzySet, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_FuzzySearchT(_coconut.NamedTuple("FuzzySearchT", [("getFuzzySearchT", 'StateT[FuzzySet, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class FuzzySearchT(_coconut_data_fields_FuzzySearchT[_coconut_typevar_M_0, _coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    newtype FuzzySearchT m a = FuzzySearchT {getFuzzySearchT :: StateT FuzzySet m a}
    """  #29 (line in Coconut source)


    #: type FuzzySearch = FuzzySearchT Identity
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('getFuzzySearchT',)  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        getFuzzySearchT: StateT[FuzzySet, _coconut_typevar_M_0, _coconut_typevar_A_0]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFuzzySearchT,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #26 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #26 (line in Coconut source)
        __iter_getitem__ = None  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFuzzySearchT',))  #26 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    FuzzySearch = _coconut.TypeAliasType("FuzzySearch", 'FuzzySearchT[Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    FuzzySearch = _coconut_type_alias('FuzzySearch', 'FuzzySearchT[Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #33 (line in Coconut source)



@_coconut_tco  #36 (line in Coconut source)
def runFuzzySearchT(  #36 (line in Coconut source)
    m: Monadic[T.Any],  #37 (line in Coconut source)
    gramSizeLower: int,  #38 (line in Coconut source)
    gramSizeUpper: int,  #39 (line in Coconut source)
    useLevenshtein: bool  #40 (line in Coconut source)
    ) -> T.Any:  #41 (line in Coconut source)
    """
    runFuzzySearchT :: Monad m => FuzzySearchT m a -> Int -> Int -> Bool -> m a
    -- starts with an emptySet of those sizes
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(evalStateT)(  #46 (line in Coconut source)
        FuzzySearchT.resolve(m).getFuzzySearchT,  #47 (line in Coconut source)
        _Simple.emptySet(gramSizeLower, gramSizeUpper, useLevenshtein))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFuzzySearchT)  #36 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def runDefaultFuzzySearchT(m: Monadic[T.Any]) -> T.Any:  #52 (line in Coconut source)
    """
    runDefaultFuzzySearchT :: Monad m => FuzzySearchT m a -> m a
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(runFuzzySearchT)(m, 2, 3, True)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runDefaultFuzzySearchT)  #52 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def runFuzzySearch(  #59 (line in Coconut source)
    m: Monadic[_coconut_typevar_A_2],  #60 (line in Coconut source)
    gramSizeLower: int,  #61 (line in Coconut source)
    gramSizeUpper: int,  #62 (line in Coconut source)
    useLevenshtein: bool) -> _coconut_typevar_A_2:  #63 (line in Coconut source)
    """
    runFuzzySearch :: FuzzySearch a -> Int -> Int -> Bool -> a
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((runIdentity))(  #68 (line in Coconut source)
        (asTypeOf)(  #70 (line in Coconut source)
        runFuzzySearchT(m, gramSizeLower, gramSizeUpper, useLevenshtein),  #69 (line in Coconut source)
        Identity(None)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFuzzySearch)  #59 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def runDefaultFuzzySearch(m: Monadic[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #75 (line in Coconut source)
    """
    runDefaultFuzzySearch :: FuzzySearch a -> a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(runFuzzySearch)(m, 2, 3, True)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runDefaultFuzzySearch)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def add(text: str) -> Monadic[bool]:  #82 (line in Coconut source)
    """
    add :: MonadFuzzySearch m => Text -> m Bool
    -- the result says whether the text is new
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(state)(_coconut_partial(_Simple.addToSet, text))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def add_(text: str) -> Monadic[T.Any]:  #90 (line in Coconut source)
    """
    add_ :: MonadFuzzySearch m => Text -> m ()
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(state)(lambda fuzzy: ((), _Simple.add(text, fuzzy)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add_)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def addMany(texts: _coconut.typing.Iterable[str]) -> Monadic[T.List[str]]:  #97 (line in Coconut source)
    """
    addMany :: MonadFuzzySearch m => [Text] -> m [Text]
    -- the result has the texts that are new
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(state)(_coconut_partial(_Simple.addManyToSet, texts))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMany)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def addMany_(texts: _coconut.typing.Iterable[str]) -> Monadic[T.Any]:  #105 (line in Coconut source)
    """
    addMany_ :: MonadFuzzySearch m => [Text] -> m ()
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(state)(lambda fuzzy: ((), _Simple.addMany(texts, fuzzy)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMany_)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def findMin(minScore: float, text: str) -> Monadic[T.List[(_coconut.typing.Tuple[float, str])]]:  #112 (line in Coconut source)
    """
    findMin :: MonadFuzzySearch m => Double -> Text -> m [FuzzyMatch]
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(_Simple.findMin, minScore, text))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def find(text: str) -> Monadic[T.List[(_coconut.typing.Tuple[float, str])]]:  #119 (line in Coconut source)
    """
    find :: MonadFuzzySearch m => Text -> m [FuzzyMatch]
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(_Simple.find, text))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def findOneMin(minScore: float, text: str) -> Monadic[Maybe[(_coconut.typing.Tuple[float, str])]]:  #126 (line in Coconut source)
    """
    findOneMin :: MonadFuzzySearch m => Double -> Text -> m (Maybe FuzzyMatch)
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(_Simple.findOneMin, minScore, text))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findOneMin)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def findOne(text: str) -> Monadic[Maybe[(_coconut.typing.Tuple[float, str])]]:  #133 (line in Coconut source)
    """
    findOne :: MonadFuzzySearch m => Text -> m (Maybe FuzzyMatch)
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(_Simple.findOne, text))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findOne)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def closestMatchMin(minScore: float, text: str) -> Monadic[Maybe[str]]:  #140 (line in Coconut source)
    """
    closestMatchMin :: MonadFuzzySearch m => Double -> Text -> m (Maybe Text)
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(_Simple.closestMatchMin, minScore, text))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestMatchMin)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def closestMatch(text: str) -> Monadic[Maybe[str]]:  #147 (line in Coconut source)
    """
    closestMatch :: MonadFuzzySearch m => Text -> m (Maybe Text)
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(_Simple.closestMatch, text))  #151 (line in Coconut source)


#: values :: MonadFuzzySearch m => m [Text]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestMatch)  #147 (line in Coconut source)


values: Monadic[T.List[str]] = gets(_Simple.values)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
#: size :: MonadFuzzySearch m => m Int
size: Monadic[int] = gets(_Simple.size)  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
#: isEmpty :: MonadFuzzySearch m => m Bool
isEmpty: Monadic[bool] = gets(_Simple.isEmpty)  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)


__all__ = [  #162 (line in Coconut source)
    "add",  #163 (line in Coconut source)
    "add_",  #164 (line in Coconut source)
    "findMin",  #165 (line in Coconut source)
    "values",  #166 (line in Coconut source)
    "addMany",  #167 (line in Coconut source)
    "addMany_",  #168 (line in Coconut source)
    "find",  #169 (line in Coconut source)
    "findOne",  #170 (line in Coconut source)
    "findOneMin",  #171 (line in Coconut source)
    "closestMatch",  #172 (line in Coconut source)
    "closestMatchMin",  #173 (line in Coconut source)
    "size",  #174 (line in Coconut source)
    "isEmpty",  #175 (line in Coconut source)
    "FuzzySearchT",  #176 (line in Coconut source)
    "FuzzySearch",  #177 (line in Coconut source)
    "runFuzzySearchT",  #178 (line in Coconut source)
    "runDefaultFuzzySearchT",  #179 (line in Coconut source)
    "runFuzzySearch",  #180 (line in Coconut source)
    "runDefaultFuzzySearch"]  #181 (line in Coconut source)
