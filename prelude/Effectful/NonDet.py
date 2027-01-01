#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xceeac0bb

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Effectful/NonDet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Effectful.NonDet (from the effectful-core package): an effect for empty and
alt (and so for guard, asum, and optional), which tries one action, and then
another if the first is empty.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.deriving import Bounded  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.deriving import Enum  #11 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.deriving import Read  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.foldable import foldr  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #15 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import LocalEnv  #16 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import localSeqUnlift  #16 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import reinterpret  #16 (line in Coconut source)
from prelude.Effectful.Error.Static import CallStack  #17 (line in Coconut source)
from prelude.Effectful.Error.Static import runError  #17 (line in Coconut source)
from prelude.Effectful.Error.Static import throwError  #17 (line in Coconut source)
from prelude.Effectful.Error.Static import tryError  #17 (line in Coconut source)
from prelude.Effectful.Internal import Action  #18 (line in Coconut source)
from prelude.Effectful.Internal import Eff  #18 (line in Coconut source)
from prelude.Effectful.Internal import Effect  #18 (line in Coconut source)
from prelude.Effectful.Internal import send  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
class NonDet(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    """
    data NonDet :: Effect where
        Empty   :: NonDet m a
        (:<|>:) :: m a -> m a -> NonDet m a
    """  #26 (line in Coconut source)


class Empty(_coconut.collections.namedtuple("Empty", ()), NonDet[T.Any]):  #29 (line in Coconut source)
    """Empty :: NonDet m a"""  #30 (line in Coconut source)


    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #29 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #29 (line in Coconut source)
        __iter_getitem__ = None  #29 (line in Coconut source)

class Plus(_coconut.NamedTuple("Plus", [("first", 'Action[T.Any]'), ("second", 'Action[T.Any]')]), NonDet[T.Any]):  #33 (line in Coconut source)
    """(:<|>:) :: m a -> m a -> NonDet m a"""  #34 (line in Coconut source)


    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('first', 'second')  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        first: Action[T.Any]  #33 (line in Coconut source)
        second: Action[T.Any]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #33 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #33 (line in Coconut source)
        __iter_getitem__ = None  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #33 (line in Coconut source)

@deriving(Ord, Enum, Bounded, Read)  #37 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OnEmptyPolicy'))  #38 (line in Coconut source)
class _coconut_union_OnEmptyPolicy(_coconut.union_base):  #38 (line in Coconut source)
    """
    data OnEmptyPolicy = OnEmptyKeep | OnEmptyRollback
    -- whether what an action did to the state of the effects is undone if it
    --  turns out to be empty
    """  #43 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OnEmptyKeep], _coconut.typing.Type[OnEmptyRollback]], ...]]'  #38 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OnEmptyPolicy]]'  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_union_variants = ('OnEmptyKeep', 'OnEmptyRollback')  #38 (line in Coconut source)
class OnEmptyKeep(_coconut_union_OnEmptyPolicy, _coconut.collections.namedtuple("OnEmptyKeep", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class OnEmptyRollback(_coconut_union_OnEmptyPolicy, _coconut.collections.namedtuple("OnEmptyRollback", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)



if TYPE_CHECKING:  #38 (line in Coconut source)
    OnEmptyPolicy: _coconut.typing.TypeAlias = OnEmptyKeep | OnEmptyRollback  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _coconut_union_OnEmptyPolicy.__union_variants__ = (OnEmptyKeep, OnEmptyRollback)  #38 (line in Coconut source)
    _coconut_union_OnEmptyPolicy.__union__ = _coconut_union_OnEmptyPolicy  #38 (line in Coconut source)
    OnEmptyPolicy = _coconut_union_OnEmptyPolicy  #38 (line in Coconut source)

class _ErrorEmpty(_coconut.collections.namedtuple("_ErrorEmpty", ())):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

    def __show__(self) -> str:  #49 (line in Coconut source)
        return "Effectful.NonDet.ErrorEmpty"  #49 (line in Coconut source)


    #: gets the effects' states, for an action that puts them back

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #49 (line in Coconut source)

_backup: Eff[Eff[T.Any]] = Eff(lambda env: _restoring([  #53 (line in Coconut source)
    (ref, unIO(readIORef(ref))) for ref in env.values() if (isinstance)(ref, IORef)]))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _restoring(saved: _coconut.typing.Sequence[(_coconut.typing.Tuple[IORef[T.Any], T.Any])]) -> Eff[T.Any]:  #58 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda _: consume((unIO(writeIORef(ref, value)) for ref, value in saved)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_restoring)  #58 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _undoing(policy: OnEmptyPolicy) -> Eff[Eff[T.Any]]:  #62 (line in Coconut source)
    if (_coconut.isinstance)(policy, OnEmptyRollback):  #63 (line in Coconut source)
        return _backup  #63 (line in Coconut source)
    return _coconut_tail_call_of(Eff.__pure__)(Eff.__pure__(()))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_undoing)  #62 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def runNonDet(policy: OnEmptyPolicy, m: Action[_coconut_typevar_A_1]) -> Eff[Either[CallStack, _coconut_typevar_A_1]]:  #66 (line in Coconut source)
    """
    runNonDet :: HasCallStack => OnEmptyPolicy -> Eff (NonDet : es) a -> Eff es (Either CallStack a)
    -- a Left if m is empty in the end, with where that came from
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret)(_coconut_partial(_run_empty, policy), NonDet, _coconut_partial(_handle, policy), m)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runNonDet)  #66 (line in Coconut source)


@do  #74 (line in Coconut source)
@_coconut_lazy_annotated  #75 (line in Coconut source)
async def _run_empty(  #75 (line in Coconut source)
    policy: OnEmptyPolicy,  #76 (line in Coconut source)
    m: Action[T.Any]  #77 (line in Coconut source)
    ) -> Eff[Either[CallStack, T.Any]]:  #78 (line in Coconut source)
    undo = await _undoing(policy)  #79 (line in Coconut source)
    _coconut_case_match_to_0 = await runError(m, _ErrorEmpty)  #80 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #81 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #81 (line in Coconut source)
        x = _coconut.unmatched  #81 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #81 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #81 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #81 (line in Coconut source)
            _coconut_case_match_check_0 = True  #81 (line in Coconut source)
    if _coconut_case_match_check_0:  #81 (line in Coconut source)
        x = _coconut_match_set_name_x  #81 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
        return pure(Right(x))  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            _coconut_match_set_name_stack = _coconut.unmatched  #83 (line in Coconut source)
            stack = _coconut.unmatched  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #83 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #83 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_temp_2[0]  #83 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_0:  #83 (line in Coconut source)
            stack = _coconut_match_set_name_stack  #83 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #83 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((stack, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
            await undo  #84 (line in Coconut source)
            return pure(Left(stack))  #85 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #80 (line in Coconut source)
                _coconut.match_already_handled()  #80 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #80 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #80 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_0))[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #80 (line in Coconut source)
                    _coconut.match_already_handled()  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #80 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #80 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #80 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _handle(policy: OnEmptyPolicy, env: LocalEnv, op: NonDet[T.Any]) -> Eff[T.Any]:  #88 (line in Coconut source)

        if _coconut.isinstance(op, Plus):  #90 (line in Coconut source)
            first = op.first  #90 (line in Coconut source)
            second = op.second  #90 (line in Coconut source)
            return (bind)(_undoing(policy), (lambda undo: (  #90 (line in Coconut source)
                localSeqUnlift(env, lambda unlift: (bind)(tryError(unlift(first), _ErrorEmpty), _coconut_lambda_partial(either,  #91 (line in Coconut source)
                    lambda _: (bind)(undo, (lambda _: unlift(second))), Eff.__pure__))))))  #92 (line in Coconut source)
        return throwError(_ErrorEmpty())  #95 (line in Coconut source)


#: emptyEff :: (HasCallStack, NonDet :> es) => Eff es a
else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('3 policy, env, op', {"policy": 'OnEmptyPolicy', "env": 'LocalEnv', "op": 'NonDet[T.Any]', "return": 'Eff[T.Any]'})  #88 (line in Coconut source)
    def _handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("policy" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[1]  #90 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Plus):  #90 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Plus, 'Plus', 2)  #90 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_4[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_match_temp_4[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #90 (line in Coconut source)
                env = _coconut_match_set_name_env  #90 (line in Coconut source)
                first = _coconut_match_set_name_first  #90 (line in Coconut source)
                second = _coconut_match_set_name_second  #90 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_undoing(policy), (lambda undo: (  #90 (line in Coconut source)
                    localSeqUnlift(env, lambda unlift: (bind)(tryError(unlift(first), _ErrorEmpty), _coconut_lambda_partial(either,  #91 (line in Coconut source)
                        lambda _: (bind)(undo, (lambda _: unlift(second))), Eff.__pure__))))))  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 3:  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)

                return _coconut_tail_call_of(throwError)(_ErrorEmpty())  #95 (line in Coconut source)




        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




emptyEff: Eff[T.Any] = send(Empty())  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def plusEff(first: Action[_coconut_typevar_A_2], second: Action[_coconut_typevar_B_0]) -> Eff[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_0]]:  #102 (line in Coconut source)
    """
    plusEff :: (HasCallStack, NonDet :> es) => Eff es a -> Eff es a -> Eff es a
    -- alt, which also works
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(send)(Plus(first, second))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusEff)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def sumEff(ms: _coconut.typing.Iterable[Action[T.Any]]) -> Eff[T.Any]:  #110 (line in Coconut source)
    """
    sumEff :: (HasCallStack, Foldable t, NonDet :> es) => t (Eff es a) -> Eff es a
    -- the first that isn't empty
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(plusEff, emptyEff, ms)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumEff)  #110 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "NonDet",  #119 (line in Coconut source)
    "Empty",  #120 (line in Coconut source)
    "Plus",  #121 (line in Coconut source)
    "OnEmptyPolicy",  #122 (line in Coconut source)
    "runNonDet",  #123 (line in Coconut source)
    "emptyEff",  #124 (line in Coconut source)
    "plusEff",  #125 (line in Coconut source)
    "sumEff",  #126 (line in Coconut source)
    "OnEmptyKeep",  #127 (line in Coconut source)
    "OnEmptyRollback"]  #128 (line in Coconut source)
