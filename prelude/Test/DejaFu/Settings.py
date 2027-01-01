#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x85b4c264

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/DejaFu/Settings.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DejaFu.Settings: how to look for the results of a concurrent program.

Haskell sets these with lenses, and so can you, as in
defaultSettings `set_` … with Control.Lens, or just replace a field:

    defaultSettings._replace(way=systematically(noBounds), safeIO=True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.Control.Lens import Lens  #13 (line in Coconut source)
from prelude.Control.Lens import lens  #13 (line in Coconut source)
from prelude.System.Random import randomR  #14 (line in Coconut source)
from prelude.Test.DejaFu.Types import Bounds  #15 (line in Coconut source)
from prelude.Test.DejaFu.Types import Discard  #15 (line in Coconut source)
from prelude.Test.DejaFu.Types import DiscardResultAndTrace  #15 (line in Coconut source)
from prelude.Test.DejaFu.Types import DiscardTrace  #15 (line in Coconut source)
from prelude.Test.DejaFu.Types import MemType  #15 (line in Coconut source)
from prelude.Test.DejaFu.Types import PartialStoreOrder  #15 (line in Coconut source)
from prelude.Test.DejaFu.Types import Result  #15 (line in Coconut source)
from prelude.Test.DejaFu.Types import SequentialConsistency  #15 (line in Coconut source)
from prelude.Test.DejaFu.Types import TotalStoreOrder  #15 (line in Coconut source)


class _coconut_union_Way(_coconut.union_base):  #28 (line in Coconut source)
    """
    data Way
    -- which schedules to try: see systematically, randomly, and uniformly
    """  #32 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Systematic], _coconut.typing.Type[Randomly]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Way]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Systematic', 'Randomly')  #28 (line in Coconut source)

    def __show__(self: Way) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)
        _coconut_case_match_to_0 = self  #38 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #39 (line in Coconut source)
            _coconut_match_set_name_bounds = _coconut.unmatched  #39 (line in Coconut source)
            bounds = _coconut.unmatched  #39 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Systematic):  #39 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Systematic and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Systematic, 'Systematic', 1)  #39 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #39 (line in Coconut source)
                _coconut_match_set_name_bounds = _coconut_match_temp_0[0]  #39 (line in Coconut source)
                _coconut_case_match_check_0 = True  #39 (line in Coconut source)
        if _coconut_case_match_check_0:  #39 (line in Coconut source)
            bounds = _coconut_match_set_name_bounds  #39 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #39 (line in Coconut source)
            return f"Systematic ({bounds})"  #39 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #40 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #40 (line in Coconut source)
                n = _coconut.unmatched  #40 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Randomly):  #40 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Randomly and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, Randomly, 'Randomly', 3)  #40 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #40 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[2]  #40 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_case_match_check_0:  #40 (line in Coconut source)
                n = _coconut_match_set_name_n  #40 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #40 (line in Coconut source)
                return f"Randomly <f> <gen> {n}"  #40 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Systematic) or _coconut.isinstance(_coconut_case_match_to_0, Randomly):  #38 (line in Coconut source)
                    _coconut.match_already_handled()  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #38 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #38 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #38 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Way = _coconut.class_named(_coconut_py_str('Way'))(_coconut_union_Way)  #28 (line in Coconut source)
class Systematic(_coconut_union_Way, _coconut.NamedTuple("Systematic", [("bounds", 'Bounds')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('bounds',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        bounds: Bounds  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bounds,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bounds',))  #33 (line in Coconut source)
class Randomly(_coconut_union_Way, _coconut.NamedTuple("Randomly", [("weigh", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[int, T.Any])]'), ("gen", 'T.Any'), ("count", 'int')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('weigh', 'gen', 'count')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        weigh: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[int, T.Any])]  #34 (line in Coconut source)
        gen: T.Any  #34 (line in Coconut source)
        count: int  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weigh, gen, count,) = _coconut.data_field_getters(3)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weigh', 'gen', 'count'))  #34 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Way: _coconut.typing.TypeAlias = Systematic | Randomly  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_Way.__union_variants__ = (Systematic, Randomly)  #28 (line in Coconut source)
    _coconut_union_Way.__union__ = _coconut_union_Way  #28 (line in Coconut source)
    Way = _coconut_union_Way  #28 (line in Coconut source)

def systematically(bounds: Bounds) -> Way:  #43 (line in Coconut source)
    """
    systematically :: Bounds -> Way
    -- all of the schedules that are different within the bounds, so that no
    --  result that they allow is missed
    """  #48 (line in Coconut source)
    return Systematic(bounds)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(systematically)  #43 (line in Coconut source)


def randomly(gen: T.Any, n: int) -> Way:  #52 (line in Coconut source)
    """
    randomly :: RandomGen g => g -> Int -> Way
    -- n schedules that are chosen at random, in each of which some threads are
    --  likelier than others to go on
    """  #57 (line in Coconut source)
    return Randomly(_coconut_partial(randomR, (1, 50)), gen, n)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomly)  #52 (line in Coconut source)


def uniformly(gen: T.Any, n: int) -> Way:  #61 (line in Coconut source)
    """
    uniformly :: RandomGen g => g -> Int -> Way
    -- n schedules that are chosen at random, with every thread equally likely
    """  #65 (line in Coconut source)
    return Randomly(lambda g: (1, g), gen, n)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformly)  #61 (line in Coconut source)


defaultPreemptionBound = 2  #69 (line in Coconut source)
defaultFairBound = 5  #70 (line in Coconut source)

#: defaultBounds :: Bounds
#: -- at most 2 interruptions, which is enough for most bugs, and yields that differ by at most 5
defaultBounds = Bounds(defaultPreemptionBound, defaultFairBound)  #74 (line in Coconut source)

#: noBounds :: Bounds
#: -- everything, which might not end if threads can wait for each other in a loop
noBounds = Bounds(None, None)  #78 (line in Coconut source)

#: defaultWay :: Way
defaultWay: Way = systematically(defaultBounds)  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)

#: defaultMemType :: MemType
defaultMemType: MemType = TotalStoreOrder()  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #87 (line in Coconut source)
if TYPE_CHECKING:  #87 (line in Coconut source)
    class _coconut_data_fields_Settings(_coconut.typing.Tuple['Way', '_coconut.typing.Optional[int]', 'MemType', '_coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], _coconut.typing.Optional[Discard]])]', '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0], str])]', '_coconut.typing.Optional[(_coconut.typing.Callable[[str], IO[T.Any]])]', 'bool', '_coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], bool])]', '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool])]', 'bool', 'bool', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #87 (line in Coconut source)
        __match_args__ = ('way', 'lengthBound', 'memtype', 'discard', 'debugShow', 'debugPrint', 'debugFatal', 'earlyExit', 'equality', 'simplify', 'safeIO', 'showAborts')  #87 (line in Coconut source)
        def __new__(cls,  #87 (line in Coconut source)
            way: 'Way',  #88 (line in Coconut source)
            lengthBound: '_coconut.typing.Optional[int]',  #89 (line in Coconut source)
            memtype: 'MemType',  #90 (line in Coconut source)
            discard: '_coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], _coconut.typing.Optional[Discard]])]',  #91 (line in Coconut source)
            debugShow: '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0], str])]',  #92 (line in Coconut source)
            debugPrint: '_coconut.typing.Optional[(_coconut.typing.Callable[[str], IO[T.Any]])]',  #93 (line in Coconut source)
            debugFatal: 'bool',  #94 (line in Coconut source)
            earlyExit: '_coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], bool])]',  #95 (line in Coconut source)
            equality: '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool])]',  #96 (line in Coconut source)
            simplify: 'bool',  #97 (line in Coconut source)
            safeIO: 'bool',  #98 (line in Coconut source)
            showAborts: 'bool'):  #99 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def way(self) -> 'Way':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def lengthBound(self) -> '_coconut.typing.Optional[int]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def memtype(self) -> 'MemType':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def discard(self) -> '_coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], _coconut.typing.Optional[Discard]])]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def debugShow(self) -> '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0], str])]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def debugPrint(self) -> '_coconut.typing.Optional[(_coconut.typing.Callable[[str], IO[T.Any]])]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def debugFatal(self) -> 'bool':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def earlyExit(self) -> '_coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], bool])]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def equality(self) -> '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool])]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def simplify(self) -> 'bool':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def safeIO(self) -> 'bool':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def showAborts(self) -> 'bool':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    class _coconut_data_fields_Settings(_coconut.NamedTuple("Settings", [("way", 'Way'), ("lengthBound", '_coconut.typing.Optional[int]'), ("memtype", 'MemType'), ("discard", '_coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], _coconut.typing.Optional[Discard]])]'), ("debugShow", '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0], str])]'), ("debugPrint", '_coconut.typing.Optional[(_coconut.typing.Callable[[str], IO[T.Any]])]'), ("debugFatal", 'bool'), ("earlyExit", '_coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], bool])]'), ("equality", '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool])]'), ("simplify", 'bool'), ("safeIO", 'bool'), ("showAborts", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #87 (line in Coconut source)
        __slots__ = ()  #87 (line in Coconut source)
class Settings(_coconut_data_fields_Settings[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #87 (line in Coconut source)
    """
    data Settings n a
    -- way: which schedules to try
    -- lengthBound: how many steps an execution can have (no bound by default)
    -- memtype: when a write to an IORef is seen by other threads
    -- discard: what not to keep of a result, which saves memory
    -- earlyExit: whether to stop at a result, without looking for any others
    -- equality: when two results are the same, to only keep the first of each
    -- simplify: whether to look for a simpler execution with each result
    -- safeIO: whether the IO that's not of MVars, IORefs, … can be done in any
    --  order, which makes for fewer schedules
    -- showAborts: whether to keep the executions that went over a bound
    -- debugShow, debugPrint, debugFatal: for finding out what simplify does
    """  #114 (line in Coconut source)


    #: defaultSettings :: Applicative n => Settings n a
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('way', 'lengthBound', 'memtype', 'discard', 'debugShow', 'debugPrint', 'debugFatal', 'earlyExit', 'equality', 'simplify', 'safeIO', 'showAborts')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        way: Way  #87 (line in Coconut source)
        lengthBound: _coconut.typing.Optional[int]  #87 (line in Coconut source)
        memtype: MemType  #87 (line in Coconut source)
        discard: _coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], _coconut.typing.Optional[Discard]])]  #87 (line in Coconut source)
        debugShow: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0], str])]  #87 (line in Coconut source)
        debugPrint: _coconut.typing.Optional[(_coconut.typing.Callable[[str], IO[T.Any]])]  #87 (line in Coconut source)
        debugFatal: bool  #87 (line in Coconut source)
        earlyExit: _coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], bool])]  #87 (line in Coconut source)
        equality: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool])]  #87 (line in Coconut source)
        simplify: bool  #87 (line in Coconut source)
        safeIO: bool  #87 (line in Coconut source)
        showAborts: bool  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (way, lengthBound, memtype, discard, debugShow, debugPrint, debugFatal, earlyExit, equality, simplify, safeIO, showAborts,) = _coconut.data_field_getters(12)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    def __new__(cls,  #87 (line in Coconut source)
        way: Way=defaultWay,  #88 (line in Coconut source)
        lengthBound: _coconut.typing.Optional[int]=None,  #89 (line in Coconut source)
        memtype: MemType=defaultMemType,  #90 (line in Coconut source)
        discard: _coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], _coconut.typing.Optional[Discard]])]=None,  #91 (line in Coconut source)
        debugShow: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0], str])]=None,  #92 (line in Coconut source)
        debugPrint: _coconut.typing.Optional[(_coconut.typing.Callable[[str], IO[T.Any]])]=None,  #93 (line in Coconut source)
        debugFatal: bool=False,  #94 (line in Coconut source)
        earlyExit: _coconut.typing.Optional[(_coconut.typing.Callable[[Result[_coconut_typevar_A_0]], bool])]=None,  #95 (line in Coconut source)
        equality: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool])]=None,  #96 (line in Coconut source)
        simplify: bool=False,  #97 (line in Coconut source)
        safeIO: bool=False,  #98 (line in Coconut source)
        showAborts: bool=False):  #99 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (way, lengthBound, memtype, discard, debugShow, debugPrint, debugFatal, earlyExit, equality, simplify, safeIO, showAborts))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11]}  #87 (line in Coconut source)
        _field_defaults = {"way": __new__.__defaults__[0], "lengthBound": __new__.__defaults__[1], "memtype": __new__.__defaults__[2], "discard": __new__.__defaults__[3], "debugShow": __new__.__defaults__[4], "debugPrint": __new__.__defaults__[5], "debugFatal": __new__.__defaults__[6], "earlyExit": __new__.__defaults__[7], "equality": __new__.__defaults__[8], "simplify": __new__.__defaults__[9], "safeIO": __new__.__defaults__[10], "showAborts": __new__.__defaults__[11]}  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('way', 'lengthBound', 'memtype', 'discard', 'debugShow', 'debugPrint', 'debugFatal', 'earlyExit', 'equality', 'simplify', 'safeIO', 'showAborts'))  #87 (line in Coconut source)

defaultSettings: Settings[T.Any] = Settings()  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


def fromWayAndMemType(way: Way, memtype: MemType) -> Settings[T.Any]:  #121 (line in Coconut source)
    """
    fromWayAndMemType :: Applicative n => Way -> MemType -> Settings n a
    """  #124 (line in Coconut source)
    return Settings(way=way, memtype=memtype)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWayAndMemType)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _field(name: str) -> Lens:  #128 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_complex_partial(getattr, {1: name}, 2, ()), lambda settings, x: settings._replace(**{name: x}))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #128 (line in Coconut source)


lway: Lens = _field("way")  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)
llengthBound: Lens = _field("lengthBound")  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
lmemtype: Lens = _field("memtype")  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)
ldiscard: Lens = _field("discard")  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
ldebugShow: Lens = _field("debugShow")  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)
ldebugPrint: Lens = _field("debugPrint")  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
ldebugFatal: Lens = _field("debugFatal")  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)
learlyExit: Lens = _field("earlyExit")  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
lequality: Lens = _field("equality")  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)
lsimplify: Lens = _field("simplify")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)
lsafeIO: Lens = _field("safeIO")  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
lshowAborts: Lens = _field("showAborts")  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


__all__ = [  #146 (line in Coconut source)
    "Settings",  #147 (line in Coconut source)
    "defaultSettings",  #148 (line in Coconut source)
    "fromWayAndMemType",  #149 (line in Coconut source)
    "Way",  #150 (line in Coconut source)
    "defaultWay",  #151 (line in Coconut source)
    "systematically",  #152 (line in Coconut source)
    "randomly",  #153 (line in Coconut source)
    "uniformly",  #154 (line in Coconut source)
    "Bounds",  #155 (line in Coconut source)
    "defaultBounds",  #156 (line in Coconut source)
    "defaultPreemptionBound",  #157 (line in Coconut source)
    "defaultFairBound",  #158 (line in Coconut source)
    "noBounds",  #159 (line in Coconut source)
    "MemType",  #160 (line in Coconut source)
    "SequentialConsistency",  #161 (line in Coconut source)
    "TotalStoreOrder",  #162 (line in Coconut source)
    "PartialStoreOrder",  #163 (line in Coconut source)
    "defaultMemType",  #164 (line in Coconut source)
    "Discard",  #165 (line in Coconut source)
    "DiscardTrace",  #166 (line in Coconut source)
    "DiscardResultAndTrace",  #167 (line in Coconut source)
    "lway",  #168 (line in Coconut source)
    "llengthBound",  #169 (line in Coconut source)
    "lmemtype",  #170 (line in Coconut source)
    "ldiscard",  #171 (line in Coconut source)
    "ldebugShow",  #172 (line in Coconut source)
    "ldebugPrint",  #173 (line in Coconut source)
    "ldebugFatal",  #174 (line in Coconut source)
    "learlyExit",  #175 (line in Coconut source)
    "lequality",  #176 (line in Coconut source)
    "lsimplify",  #177 (line in Coconut source)
    "lsafeIO",  #178 (line in Coconut source)
    "lshowAborts"]  #179 (line in Coconut source)
