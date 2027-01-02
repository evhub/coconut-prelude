#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde956ac6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/Flag.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.Flag: a package's flags, and what they're set to.

    prettyShow(mkFlagAssignment([(FlagName("dev"), True)]))  # "+dev"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Distribution.Parsec import ParsecParser  #9 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #10 (line in Coconut source)
from prelude.Text.Parsec import _matching  #11 (line in Coconut source)
from prelude.Text.Parsec import char  #11 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #11 (line in Coconut source)
from prelude.Text.Parsec import sepEndBy  #11 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  #11 (line in Coconut source)
from prelude.Text.Parsec import space  #11 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #14 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #14 (line in Coconut source)
from prelude.base.show import ShowS  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)


@deriving(Ord, Read)  #19 (line in Coconut source)
class FlagName(_coconut.NamedTuple("FlagName", [("unFlagName", 'str')])):  #20 (line in Coconut source)
    """
    newtype FlagName deriving (Eq, Ord, Show, Read)
    """  #23 (line in Coconut source)

    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('unFlagName',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        unFlagName: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unFlagName,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

    @_coconut_tco  #25 (line in Coconut source)
    def __pretty__(self) -> Doc:  #25 (line in Coconut source)
        return _coconut_tail_call_of(text)(self.unFlagName)  #25 (line in Coconut source)


    @staticmethod  #27 (line in Coconut source)
    def __parsec__() -> ParsecParser[FlagName]:  #28 (line in Coconut source)
        return _flag_name  #28 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unFlagName',))  #28 (line in Coconut source)

_flag_name: ParsecParser[FlagName] = _matching(r"\w[\w-]*").__fmap__(  #31 (line in Coconut source)
    lambda name: FlagName(name.lower()))  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


class PackageFlag(_coconut.NamedTuple("PackageFlag", [("flagName", 'FlagName'), ("flagDescription", 'str'), ("flagDefault", 'bool'), ("flagManual", 'bool')])):  #36 (line in Coconut source)
    """
    data PackageFlag = MkPackageFlag
        { flagName :: FlagName, flagDescription :: String
        , flagDefault :: Bool, flagManual :: Bool }
        deriving (Eq, Show)
    -- a flag that isn't manual can be changed to find packages that go together
    """  #48 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('flagName', 'flagDescription', 'flagDefault', 'flagManual')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        flagName: FlagName  #36 (line in Coconut source)
        flagDescription: str  #36 (line in Coconut source)
        flagDefault: bool  #36 (line in Coconut source)
        flagManual: bool  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flagName, flagDescription, flagDefault, flagManual,) = _coconut.data_field_getters(4)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    def __new__(cls,  #36 (line in Coconut source)
        flagName: FlagName,  #37 (line in Coconut source)
        flagDescription: str="",  #38 (line in Coconut source)
        flagDefault: bool=True,  #39 (line in Coconut source)
        flagManual: bool=False):  #40 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (flagName, flagDescription, flagDefault, flagManual))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #36 (line in Coconut source)
        _field_defaults = {"flagDescription": __new__.__defaults__[0], "flagDefault": __new__.__defaults__[1], "flagManual": __new__.__defaults__[2]}  #36 (line in Coconut source)
    __record_syntax__ = True  #50 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flagName', 'flagDescription', 'flagDefault', 'flagManual'))  #50 (line in Coconut source)

def emptyFlag(name: FlagName) -> PackageFlag:  #53 (line in Coconut source)
    """
    emptyFlag :: FlagName -> PackageFlag
    """  #56 (line in Coconut source)
    return PackageFlag(name)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyFlag)  #53 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields_FlagAssignment(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("FlagAssignment", [("values", 'T.Mapping[FlagName, (_coconut.typing.Tuple[int, bool])]')])):  #60 (line in Coconut source)
        pass  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _coconut_data_fields_FlagAssignment = _coconut.NamedTuple("FlagAssignment", [("values", 'T.Mapping[FlagName, (_coconut.typing.Tuple[int, bool])]')])  #60 (line in Coconut source)
class FlagAssignment(_coconut_data_fields_FlagAssignment):  #60 (line in Coconut source)
    """
    newtype FlagAssignment deriving (Eq, Ord, Show)
    -- each flag's value, and how often it was given, which isn't compared
    """  #64 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('values',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        values: T.Mapping[FlagName, (_coconut.typing.Tuple[int, bool])]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    @_coconut_tco  #66 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #66 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, self.values)  #66 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #68 (line in Coconut source)
        return (_coconut.isinstance)(other, FlagAssignment) and unFlagAssignment(self) == unFlagAssignment(  #69 (line in Coconut source)
            other)  #70 (line in Coconut source)


    def __hash__(self) -> int:  #73 (line in Coconut source)
        return hash(tuple(unFlagAssignment(self)))  #73 (line in Coconut source)


    def __lt__(self, other: FlagAssignment) -> bool:  #75 (line in Coconut source)
        return unFlagAssignment(self) < unFlagAssignment(other)  #76 (line in Coconut source)


    def __le__(self, other: FlagAssignment) -> bool:  #78 (line in Coconut source)
        return unFlagAssignment(self) <= unFlagAssignment(other)  #79 (line in Coconut source)


    def __gt__(self, other: FlagAssignment) -> bool:  #81 (line in Coconut source)
        return unFlagAssignment(self) > unFlagAssignment(other)  #82 (line in Coconut source)


    def __ge__(self, other: FlagAssignment) -> bool:  #84 (line in Coconut source)
        return unFlagAssignment(self) >= unFlagAssignment(other)  #85 (line in Coconut source)


    def __mappend__(self, other: FlagAssignment) -> FlagAssignment:  #87 (line in Coconut source)
        return FlagAssignment(reduce(_insert, other.values.items(), self.values))  #88 (line in Coconut source)


    @staticmethod  #90 (line in Coconut source)
    def __mempty__() -> FlagAssignment:  #91 (line in Coconut source)
        return FlagAssignment(_coconut_frozendict())  #91 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __pretty__(self) -> Doc:  #93 (line in Coconut source)
        return _coconut_tail_call_of(dispFlagAssignment)(self)  #93 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    def __parsec__() -> ParsecParser[FlagAssignment]:  #96 (line in Coconut source)
        return parsecFlagAssignment  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values',))  #96 (line in Coconut source)

def _insert(  #99 (line in Coconut source)
    values: T.Mapping[FlagName, (_coconut.typing.Tuple[int, bool])],  #100 (line in Coconut source)
    item: (_coconut.typing.Tuple[FlagName, (_coconut.typing.Tuple[int, bool])])  #101 (line in Coconut source)
    ) -> T.Mapping[FlagName, (_coconut.typing.Tuple[int, bool])]:  #102 (line in Coconut source)
    _coconut_where_name_0, (_coconut_where_times_0, _coconut_where_value_0) = item  #104 (line in Coconut source)


    return _coconut_frozendict({**values, _coconut_where_name_0: (values.get(_coconut_where_name_0, (0, _coconut_where_value_0))[0] + _coconut_where_times_0, _coconut_where_value_0)})  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert)  #99 (line in Coconut source)


def mkFlagAssignment(flags: _coconut.typing.Iterable[(_coconut.typing.Tuple[FlagName, bool])]) -> FlagAssignment:  #107 (line in Coconut source)
    """
    mkFlagAssignment :: [(FlagName, Bool)] -> FlagAssignment
    -- the last value of each
    """  #111 (line in Coconut source)
    return FlagAssignment(reduce(_insert, ((name, (1, value)) for name, value in flags), _coconut_frozendict()))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFlagAssignment)  #107 (line in Coconut source)


def unFlagAssignment(flags: FlagAssignment) -> T.List[(_coconut.typing.Tuple[FlagName, bool])]:  #115 (line in Coconut source)
    """
    unFlagAssignment :: FlagAssignment -> [(FlagName, Bool)]
    """  #118 (line in Coconut source)
    return sorted(((name, value) for name, (_n, value) in flags.values.items()))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unFlagAssignment)  #115 (line in Coconut source)


def nullFlagAssignment(flags: FlagAssignment) -> bool:  #122 (line in Coconut source)
    """
    nullFlagAssignment :: FlagAssignment -> Bool
    """  #125 (line in Coconut source)
    return not flags.values  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullFlagAssignment)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def lookupFlagAssignment(name: FlagName, flags: FlagAssignment) -> Maybe[bool]:  #129 (line in Coconut source)
    """
    lookupFlagAssignment :: FlagName -> FlagAssignment -> Maybe Bool
    """  #132 (line in Coconut source)
    if name in flags.values:  #133 (line in Coconut source)
        return _coconut_tail_call_of(Just)(flags.values[name][1])  #133 (line in Coconut source)
    return nothing  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupFlagAssignment)  #129 (line in Coconut source)


def insertFlagAssignment(  #136 (line in Coconut source)
    name: FlagName,  #137 (line in Coconut source)
    value: bool,  #138 (line in Coconut source)
    flags: FlagAssignment  #139 (line in Coconut source)
    ) -> FlagAssignment:  #140 (line in Coconut source)
    """
    insertFlagAssignment :: FlagName -> Bool -> FlagAssignment -> FlagAssignment
    """  #143 (line in Coconut source)
    return FlagAssignment(_insert(flags.values, (name, (1, value))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertFlagAssignment)  #136 (line in Coconut source)


def diffFlagAssignment(a: FlagAssignment, b: FlagAssignment) -> FlagAssignment:  #147 (line in Coconut source)
    """
    diffFlagAssignment :: FlagAssignment -> FlagAssignment -> FlagAssignment
    -- without the flags that the second one has
    """  #151 (line in Coconut source)
    return FlagAssignment(  #152 (line in Coconut source)
        frozendict(  #153 (line in Coconut source)
            {name: value for name, value in a.values.items() if name not in b.values}))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffFlagAssignment)  #147 (line in Coconut source)


def findDuplicateFlagAssignments(flags: FlagAssignment) -> _coconut.typing.Sequence[FlagName]:  #159 (line in Coconut source)
    """
    findDuplicateFlagAssignments :: FlagAssignment -> [FlagName]
    -- flags that were set more than once
    """  #163 (line in Coconut source)
    return sorted((name for name, (times, _value) in flags.values.items() if times > 1))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findDuplicateFlagAssignments)  #159 (line in Coconut source)


def showFlagValue(flag: (_coconut.typing.Tuple[FlagName, bool])) -> str:  #167 (line in Coconut source)
    """
    showFlagValue :: (FlagName, Bool) -> String
    """  #170 (line in Coconut source)
    return ("+" if flag[1] else "-") + flag[0].unFlagName  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFlagValue)  #167 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def dispFlagAssignment(flags: FlagAssignment) -> Doc:  #174 (line in Coconut source)
    """
    dispFlagAssignment :: FlagAssignment -> Doc
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of((text))(  #178 (line in Coconut source)
        " ".join(  #182 (line in Coconut source)
        (map)(showFlagValue,  #181 (line in Coconut source)
        (unFlagAssignment)(flags))))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispFlagAssignment)  #174 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def showFlagAssignment(flags: FlagAssignment) -> str:  #187 (line in Coconut source)
    """
    showFlagAssignment :: FlagAssignment -> String
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(prettyShow)(flags)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFlagAssignment)  #187 (line in Coconut source)


_on_or_off: ParsecParser[(_coconut.typing.Tuple[FlagName, bool])] = ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(  #194 (line in Coconut source)
    char("+"), _flag_name)).__fmap__(lambda name: (name, True)), ((_coconut_op_U2a_U3e)(  #195 (line in Coconut source)
    char("-"), _flag_name)).__fmap__(lambda name: (name, False))))  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)

#: parsecFlagAssignment :: CabalParsing m => m FlagAssignment
#: -- flags with a plus or a minus each, and spaces between them
parsecFlagAssignment: ParsecParser[FlagAssignment] = sepEndBy(  #201 (line in Coconut source)
    _on_or_off, skipMany1(space)  #202 (line in Coconut source)
    ).__fmap__(mkFlagAssignment)  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)

#: parsecFlagAssignmentNonEmpty :: CabalParsing m => m FlagAssignment
parsecFlagAssignmentNonEmpty: ParsecParser[FlagAssignment] = ((_coconut_op_U2a_U3e)(  #206 (line in Coconut source)
    lookAhead(_on_or_off), parsecFlagAssignment))  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)


def legacyShowFlagAssignment(flags: FlagAssignment) -> str:  #211 (line in Coconut source)
    """
    legacyShowFlagAssignment :: FlagAssignment -> String
    -- without a plus
    """  #215 (line in Coconut source)
    return " ".join(legacyShowFlagAssignment_(flags))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(legacyShowFlagAssignment)  #211 (line in Coconut source)


def legacyShowFlagAssignment_(flags: FlagAssignment) -> _coconut.typing.Sequence[str]:  #219 (line in Coconut source)
    """
    legacyShowFlagAssignment' :: FlagAssignment -> [String]
    """  #222 (line in Coconut source)
    return [("" if on else "-") + name.unFlagName for name, on in unFlagAssignment(flags)]  #223 (line in Coconut source)


#: legacyParsecFlagAssignment :: CabalParsing m => m FlagAssignment
#: -- a flag may also have no sign
if not TYPE_CHECKING: _coconut_lazy_annotate_def(legacyShowFlagAssignment_)  #219 (line in Coconut source)


legacyParsecFlagAssignment: ParsecParser[FlagAssignment] = sepEndBy((_coconut_op_U3c_U7c_U3e)(  #228 (line in Coconut source)
    _on_or_off, _flag_name.__fmap__(lambda name: (name, True))), skipMany1(space)  #229 (line in Coconut source)
    ).__fmap__(mkFlagAssignment)  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


__all__ = [  #233 (line in Coconut source)
    "diffFlagAssignment",  #234 (line in Coconut source)
    "dispFlagAssignment",  #235 (line in Coconut source)
    "emptyFlag",  #236 (line in Coconut source)
    "findDuplicateFlagAssignments",  #237 (line in Coconut source)
    "FlagAssignment",  #238 (line in Coconut source)
    "FlagName",  #239 (line in Coconut source)
    "insertFlagAssignment",  #240 (line in Coconut source)
    "legacyParsecFlagAssignment",  #241 (line in Coconut source)
    "legacyShowFlagAssignment",  #242 (line in Coconut source)
    "legacyShowFlagAssignment_",  #243 (line in Coconut source)
    "lookupFlagAssignment",  #244 (line in Coconut source)
    "mkFlagAssignment",  #245 (line in Coconut source)
    "nullFlagAssignment",  #246 (line in Coconut source)
    "PackageFlag",  #247 (line in Coconut source)
    "parsecFlagAssignment",  #248 (line in Coconut source)
    "parsecFlagAssignmentNonEmpty",  #249 (line in Coconut source)
    "showFlagAssignment",  #250 (line in Coconut source)
    "showFlagValue",  #251 (line in Coconut source)
    "unFlagAssignment"]  #252 (line in Coconut source)
